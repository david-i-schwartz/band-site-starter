#!/usr/bin/env python3
"""Browser tests for the kit. Slower than check_kit.py, and they need more:

    gem install jekyll jekyll-sitemap kramdown-parser-gfm
    pip install playwright pyyaml
    python3 _tools/browser_tests.py            (from the repository root)

Set CHROME=/path/to/chrome to use a browser that is already installed;
otherwise run "playwright install chromium" once.

Three tests, each on a throwaway copy of the site:

  1. Layout: every page, in every look, at seven screen widths. Nothing may
     scroll sideways, nothing may log an error, and every button and menu
     link must be at least 44 pixels tall.
  2. Hostile content: every box in every form is filled with text that
     tries to break out of the page or run a script. No script may run.
  3. Show dates: shows must sit in the right list today, and move to Past
     by themselves on later days, newest first, in the band's time zone.
"""
import asyncio
import datetime
import functools
import http.server
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading

import yaml
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOOKS = ["marquee", "midnight", "porch", "blackout"]
WIDTHS = [320, 380, 414, 768, 1024, 1280, 1440]
TZ = "America/New_York"
failures = []
counts = {"layout": 0, "hostile": 0, "dates": 0}


def fail(msg):
    failures.append(msg)
    print("  FAIL", msg)


def copy_site(dest):
    shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns(".git", "_site", "node_modules", "vendor"))


def build(src, out, baseurl):
    r = subprocess.run(["jekyll", "build", "-q", "-s", src, "-d", out, "--baseurl", baseurl],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout, r.stderr)
        sys.exit("The site did not build.")


def set_setting(src, key, value):
    path = os.path.join(src, "_data", "settings.yml")
    data = yaml.safe_load(open(path, encoding="utf-8"))
    data[key] = value
    yaml.safe_dump(data, open(path, "w", encoding="utf-8"), allow_unicode=True)


def html_pages(out):
    found = []
    for folder, _, files in os.walk(out):
        for fn in files:
            if fn.endswith(".html"):
                rel = os.path.relpath(os.path.join(folder, fn), out).replace(os.sep, "/")
                found.append(rel[:-len("index.html")] if rel.endswith("index.html") else rel)
    return sorted(found)


def serve(folder):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=folder)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


# ---------------------------------------------------------------- 1. layout
async def test_layout(browser, work):
    print("1. Layout")
    out = os.path.join(work, "looks")
    for look in LOOKS:
        src = os.path.join(work, "src-" + look)
        copy_site(src)
        set_setting(src, "look", look)
        # switch on the pages that are off by default, so they are tested too
        set_setting(src, "merch", "https://example.com/shop")
        press = os.path.join(src, "pages", "press.md")
        text = open(press, encoding="utf-8").read().replace("menu: false", "menu: true")
        open(press, "w", encoding="utf-8").write(text)
        build(src, os.path.join(out, look), "/" + look)
    srv, port = serve(out)
    for look in LOOKS:
        pages = html_pages(os.path.join(out, look))
        for width in WIDTHS:
            ctx = await browser.new_context(viewport={"width": width, "height": 800})
            page = await ctx.new_page()
            errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            for p in pages:
                await page.goto(f"http://127.0.0.1:{port}/{look}/{p}")
                counts["layout"] += 1
                sw = await page.evaluate("document.documentElement.scrollWidth")
                if sw > width:
                    fail(f"{look} /{p} at {width}px scrolls sideways ({sw}px wide)")
                if await page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--bg').trim() === ''"):
                    fail(f"{look} /{p}: the look's colours did not load")
                if width < 860 and await page.locator(".menu-btn").count():
                    await page.click(".menu-btn")
                small = await page.evaluate("""() => [...document.querySelectorAll('.btn, .menu-btn, .nav a, .socials a, .member-nav a, .crumb a')]
                    .filter(e => e.offsetParent !== null && e.getBoundingClientRect().height < 43.5)
                    .map(e => e.className + ' "' + e.textContent.trim().slice(0, 20) + '" ' + Math.round(e.getBoundingClientRect().height))""")
                if small:
                    fail(f"{look} /{p} at {width}px has targets under 44px: {small[:3]}")
            if errors:
                fail(f"{look} at {width}px logged errors: {errors[:2]}")
            await ctx.close()
    srv.shutdown()


# ------------------------------------------------------- 2. hostile content
ATTACK = '"><script>window.__pwned=1</script><img src=x onerror="window.__pwned=1">\'&<b>{{ 7 | times: 7 }}'
BAD_LINK = 'javascript:window.__pwned=1'


def poison(value, key=""):
    if isinstance(value, dict):
        return {k: poison(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [poison(v, key) for v in value] or [poison("x", key)]
    if isinstance(value, bool) or key in ("layout", "menu", "menu_order", "order", "date", "year", "look", "accent", "permalink"):
        return value
    return ATTACK


async def test_hostile(browser, work):
    print("2. Hostile content")
    src = os.path.join(work, "src-hostile")
    copy_site(src)
    link_keys = ("tickets", "event", "link", "bandcamp", "mailing_list", "merch", "instagram", "facebook",
                 "youtube", "tiktok", "twitch", "spotify", "photo", "logo", "hero_photo", "share_image", "icon")
    for fn in os.listdir(os.path.join(src, "_data")):
        path = os.path.join(src, "_data", fn)
        data = poison(yaml.safe_load(open(path, encoding="utf-8")))

        def links(v, k=""):
            if isinstance(v, dict):
                return {kk: links(vv, kk) for kk, vv in v.items()}
            if isinstance(v, list):
                return [links(x, k) for x in v]
            return BAD_LINK if k in link_keys else v
        data = links(data)
        if fn == "settings.yml":
            data["band_email"] = 'a@b"><script>window.__pwned=1</script>'
            data["look"] = ATTACK
            data["accent"] = ATTACK
        if fn == "photos.yml" or fn == "press.yml":
            target = data if fn == "press.yml" else data[0]
            target["photos"] = [BAD_LINK, "//evil.example/x.png", '/photos/x"onerror="window.__pwned=1']
        if fn == "releases.yml":
            data[0]["player"] = 'album=12"><script>window.__pwned=1</script>'
        yaml.safe_dump(data, open(path, "w", encoding="utf-8"), allow_unicode=True)
    for folder in ("_gigs", "_members", "pages"):
        for fn in os.listdir(os.path.join(src, folder)):
            path = os.path.join(src, folder, fn)
            text = open(path, encoding="utf-8").read()
            m = re.match(r"---\n(.*?)\n---\n?(.*)", text, flags=re.S)
            if not m:
                continue
            front = poison(yaml.safe_load(m.group(1)) or {})
            for k in list(front):
                if k in link_keys:
                    front[k] = BAD_LINK
            if folder == "_members":
                front["photos"] = [BAD_LINK]
                front["gear_photos"] = ['/photos/x"onerror="window.__pwned=1']
                front["gear"] = [ATTACK]
            open(path, "w", encoding="utf-8").write("---\n" + yaml.safe_dump(front, allow_unicode=True) + "---\n" + m.group(2))
    out = os.path.join(work, "hostile")
    build(src, out, "")
    srv, port = serve(out)
    ctx = await browser.new_context(viewport={"width": 390, "height": 800})
    page = await ctx.new_page()
    dialogs = []
    page.on("dialog", lambda d: (dialogs.append(d.message), asyncio.ensure_future(d.dismiss())))
    for p in html_pages(out):
        await page.goto(f"http://127.0.0.1:{port}/{p}")
        await page.wait_for_timeout(120)
        counts["hostile"] += 1
        if await page.evaluate("window.__pwned === 1"):
            fail(f"hostile text ran a script on /{p}")
        bad = await page.evaluate("""() => [...document.querySelectorAll('a[href], iframe[src], img[src]')]
            .map(e => e.getAttribute('href') || e.getAttribute('src'))
            .filter(u => /^\\s*(javascript|data|vbscript):/i.test(u) || u.startsWith('//'))""")
        if bad:
            fail(f"/{p} kept an unsafe address: {bad[:2]}")
        injected = await page.evaluate("document.querySelectorAll('script:not([src])').length")
        if injected > 1:  # the one inline script is the kit's own 'js' class line
            fail(f"/{p} has {injected} inline scripts; expected 1")
        if await page.evaluate("document.documentElement.getAttribute('data-look') !== 'marquee'"):
            fail(f"/{p}: a made-up look name was accepted")
        if "49" in await page.evaluate("document.querySelector('main').textContent") and "times" not in await page.content():
            fail(f"/{p}: typed text was run as template code")
    if dialogs:
        fail(f"hostile text opened a dialog: {dialogs[:1]}")
    await ctx.close()
    srv.shutdown()


# ----------------------------------------------------------- 3. show dates
def write_gig(src, day, venue):
    open(os.path.join(src, "_gigs", f"{day}-{venue.lower().replace(' ', '-')}.md"), "w", encoding="utf-8").write(
        f"---\ndate: {day}\nvenue: {venue}\ncity: Anytown\n---\n")


async def lists(page):
    return await page.evaluate("""() => ({
        up: [...document.querySelectorAll('[data-gig-list="upcoming"] > li')].map(li => li.getAttribute('data-gig-venue')),
        past: [...document.querySelectorAll('[data-gig-list="past"] > li')].map(li => li.querySelector('strong').textContent),
        next: [...document.querySelectorAll('[data-gig-list="next"] > li')].map(li => li.getAttribute('data-gig-venue')),
        noUp: [...document.querySelectorAll('[data-empty-for="upcoming"], [data-empty-for="next"]')].map(e => !e.hidden),
    })""")


def expect(name, got, want):
    counts["dates"] += 1
    if got != want:
        fail(f"show dates, {name}: got {got}, expected {want}")


async def test_dates(browser, work):
    print("3. Show dates")
    src = os.path.join(work, "src-dates")
    copy_site(src)
    for fn in os.listdir(os.path.join(src, "_gigs")):
        os.remove(os.path.join(src, "_gigs", fn))
    conf = os.path.join(src, "_config.yml")
    text = re.sub(r"^timezone:.*$", f"timezone: {TZ}", open(conf, encoding="utf-8").read(), flags=re.M)
    open(conf, "w", encoding="utf-8").write(text)
    from zoneinfo import ZoneInfo
    today = datetime.datetime.now(ZoneInfo(TZ)).date()
    day = lambda n: (today + datetime.timedelta(days=n)).isoformat()
    write_gig(src, day(-40), "Old Room")
    write_gig(src, day(-1), "Yesterday Hall")
    write_gig(src, day(0), "Tonight Club")
    write_gig(src, day(1), "Tomorrow Bar")
    write_gig(src, day(9), "Later Fest")
    out = os.path.join(work, "dates")
    env = dict(os.environ, TZ=TZ)
    r = subprocess.run(["jekyll", "build", "-q", "-s", src, "-d", out, "--baseurl", ""], capture_output=True, text=True, env=env)
    if r.returncode != 0:
        sys.exit(r.stderr)
    srv, port = serve(out)
    base = f"http://127.0.0.1:{port}"

    async def at(offset_days, hour, js=True, tz=TZ):
        """Open the site as a visitor whose clock reads the given day and hour in New York."""
        ctx = await browser.new_context(java_script_enabled=js, timezone_id=tz)
        page = await ctx.new_page()
        if js:
            local = datetime.datetime.combine(today + datetime.timedelta(days=offset_days), datetime.time(hour, 30), ZoneInfo(TZ))
            ms = int(local.timestamp() * 1000)
            await page.add_init_script(f"""(() => {{ const R = Date; const t = {ms};
                class D extends R {{ constructor(...a) {{ if (a.length) super(...a); else super(t); }} static now() {{ return t; }} }}
                window.Date = D; }})();""")
        return ctx, page

    ctx, page = await at(0, 12)
    await page.goto(base + "/shows/")
    got = await lists(page)
    expect("today, upcoming", got["up"], ["Tonight Club", "Tomorrow Bar", "Later Fest"])
    expect("today, past is newest first", got["past"], ["Yesterday Hall", "Old Room"])
    await page.goto(base + "/")
    got = await lists(page)
    expect("today, home lists the next shows", got["next"], ["Tonight Club", "Tomorrow Bar", "Later Fest"])
    visible = await page.evaluate("[...document.querySelectorAll('[data-gig-list=\"next\"] > li')].filter(li => li.offsetParent !== null).length")
    expect("today, home shows only one", visible, 1)
    await ctx.close()

    ctx, page = await at(0, 23)
    await page.goto(base + "/shows/")
    expect("11:30 pm, tonight's show is still upcoming", (await lists(page))["up"][0], "Tonight Club")
    await ctx.close()

    ctx, page = await at(1, 0)
    await page.goto(base + "/shows/")
    got = await lists(page)
    expect("12:30 am next day, upcoming", got["up"], ["Tomorrow Bar", "Later Fest"])
    expect("12:30 am next day, past", got["past"], ["Tonight Club", "Yesterday Hall", "Old Room"])
    await page.goto(base + "/")
    expect("next day, home moves on", (await lists(page))["next"][0], "Tomorrow Bar")
    await ctx.close()

    # a visitor far away sees the band's day, not their own
    ctx, page = await at(0, 23, tz="Asia/Tokyo")
    await page.goto(base + "/shows/")
    expect("visitor in Tokyo at 11:30 pm New York time", (await lists(page))["up"][0], "Tonight Club")
    await ctx.close()

    ctx, page = await at(5, 12)
    await page.goto(base + "/shows/")
    got = await lists(page)
    expect("five days on, upcoming", got["up"], ["Later Fest"])
    expect("five days on, past is newest first", got["past"], ["Tomorrow Bar", "Tonight Club", "Yesterday Hall", "Old Room"])
    await ctx.close()

    ctx, page = await at(30, 12)
    await page.goto(base + "/shows/")
    got = await lists(page)
    expect("a month on, nothing upcoming", got["up"], [])
    expect("a month on, the nothing-booked message shows", got["noUp"], [True])
    expect("a month on, past has all five", len(got["past"]), 5)
    await page.goto(base + "/")
    expect("a month on, home says nothing booked", (await lists(page))["noUp"], [True])
    await ctx.close()

    ctx, page = await at(30, 12, js=False)
    await page.goto(base + "/shows/")
    got = await lists(page)
    expect("JavaScript off, lists stay as built", got["up"], ["Tonight Club", "Tomorrow Bar", "Later Fest"])
    await ctx.close()
    srv.shutdown()


async def main():
    work = tempfile.mkdtemp(prefix="kit-tests-")
    try:
        async with async_playwright() as p:
            chrome = os.environ.get("CHROME")
            browser = await p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else await p.chromium.launch()
            await test_layout(browser, work)
            await test_hostile(browser, work)
            await test_dates(browser, work)
            await browser.close()
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(f"\nLayout: {counts['layout']} page loads. Hostile content: {counts['hostile']} pages. Show dates: {counts['dates']} checks.")
    if failures:
        print(f"{len(failures)} FAILED")
        sys.exit(1)
    print("All browser tests passed.")


asyncio.run(main())
