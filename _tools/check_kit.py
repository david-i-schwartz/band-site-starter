#!/usr/bin/env python3
"""Quick checks that need nothing but Python 3. Run from the repository root:

    python3 _tools/check_kit.py

It checks that:
  1. every look and colour pair is readable (WCAG contrast of 4.5 to 1);
  2. nothing in the styles or templates loads from another website, apart
     from the Bandcamp and YouTube players a band adds itself;
  3. the looks in the stylesheet, the templates, and the Settings form agree;
  4. the files the editing forms point at exist;
  5. no look copies the one reserved style (see RESERVED below).

Exit code 0 means everything passed.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = []


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def lum(hexcol):
    h = hexcol.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    vals = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        vals.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


css = read("assets/css/site.css")

# ---- 1. contrast -------------------------------------------------------
accents = {}
for name, deep, bright in re.findall(
        r'html\[data-accent="(\w+)"\]\s*\{\s*--a-deep:\s*(#[0-9A-Fa-f]{6});\s*--a-bright:\s*(#[0-9A-Fa-f]{6});', css):
    accents[name] = {"deep": deep, "bright": bright}
looks = {}
for name, body in re.findall(r'html(?:, html)?\[data-look="(\w+)"\]\s*\{(.*?)\}', css, flags=re.S):
    v = dict(re.findall(r'--([\w-]+):\s*([^;]+);', body))
    looks[name] = v
if len(accents) != 8:
    problems.append(f"expected 8 accent colours in site.css, found {len(accents)}")
if sorted(looks) != ["blackout", "marquee", "midnight", "porch"]:
    problems.append(f"expected four looks in site.css, found {sorted(looks)}")
NEED = 4.5
for lname, v in looks.items():
    shade = "deep" if "a-deep" in v.get("accent", "") else "bright"
    pairs = [("text on the page", v["fg"], v["bg"]), ("quiet text on the page", v["muted"], v["bg"]),
             ("text on a box", v["fg"], v["surface"]), ("quiet text on a box", v["muted"], v["surface"])]
    for aname, a in accents.items():
        col = a[shade]
        pairs += [(f"{aname} on the page", col, v["bg"]), (f"{aname} on a box", col, v["surface"]),
                  (f"button text on {aname}", v["accent-fg"], col)]
    for what, fg, bg in pairs:
        c = contrast(fg, bg)
        if c < NEED:
            problems.append(f"{lname}: {what} is {c:.2f} to 1 ({fg} on {bg}); needs {NEED}")

# ---- 2. nothing loads from outside -------------------------------------
if re.search(r'url\(\s*["\']?(https?:)?//', css) or "@import" in css:
    problems.append("site.css loads something from another website")
ALLOWED = ("bandcamp.com/EmbeddedPlayer", "i.ytimg.com/vi/", "youtube-nocookie.com/embed/", "www.youtube.com/watch",
           "pagescms.org", "en.wikipedia.org", "YOURNAME.github.io")
for folder in ("_layouts", "_includes", "assets/js"):
    for fn in sorted(os.listdir(os.path.join(ROOT, folder))):
        text = read(f"{folder}/{fn}")
        for m in re.finditer(r'https?://[\w.-]+\.[a-z]{2,}[^\s"\'<>)]*', text):
            url = m.group(0)
            if not any(a in url for a in ALLOWED):
                problems.append(f"{folder}/{fn} names an outside address: {url}")

# ---- 3. the look lists agree -------------------------------------------
look_inc = read("_includes/look.html")
m = re.search(r'assign looks = "([\w,]+)"', look_inc)
inc_looks = m.group(1).split(",") if m else []
m = re.search(r'assign accents = "([\w,]+)"', look_inc)
inc_accents = m.group(1).split(",") if m else []
pages_yml = read(".pages.yml")
form_values = re.findall(r'\{ value: "?(\w*)"?, label:', pages_yml)
for lk in inc_looks:
    if lk not in looks:
        problems.append(f"look '{lk}' is in _includes/look.html but not in site.css")
    if lk not in form_values:
        problems.append(f"look '{lk}' is not offered in the Settings form (.pages.yml)")
for ac in inc_accents:
    if ac not in accents:
        problems.append(f"colour '{ac}' is in _includes/look.html but not in site.css")
    if ac not in form_values:
        problems.append(f"colour '{ac}' is not offered in the Settings form (.pages.yml)")

# ---- 4. the forms point at real files ----------------------------------
for path in re.findall(r'^\s+path:\s*(\S+)\s*$', pages_yml, flags=re.M):
    if path.startswith("photos/"):
        continue  # upload folders are made on the first upload
    if not os.path.exists(os.path.join(ROOT, path)):
        problems.append(f".pages.yml points at {path}, which does not exist")
for font in re.findall(r'url\("\.\./fonts/([^"]+)"\)', css):
    if not os.path.exists(os.path.join(ROOT, "assets/fonts", font)):
        problems.append(f"site.css names assets/fonts/{font}, which does not exist")

# ---- 5. the reserved style ---------------------------------------------
# One style is kept for the site this kit grew out of. No look may use its
# four typefaces together, or its colour set together.
RESERVED_FONTS = ["Anton", "Courier Prime", "Special Elite", "Pirata One"]
RESERVED_COLOURS = ["#9E1B32", "#E3B23C", "#EDE6D6", "#111010"]
fonts_used = [f for f in RESERVED_FONTS if re.search(r'["\']' + re.escape(f) + r'["\']', css)]
colours_used = [c for c in RESERVED_COLOURS if c.lower() in css.lower()]
if len(fonts_used) >= 2:
    problems.append(f"site.css uses reserved typefaces together: {fonts_used}")
if len(colours_used) >= 2:
    problems.append(f"site.css uses reserved colours together: {colours_used}")

if problems:
    print(f"{len(problems)} problem(s):")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print(f"All checks passed: {len(looks)} looks x {len(accents)} colours, contrast {NEED} to 1 or better.")
