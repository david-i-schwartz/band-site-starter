# Band website starter: setup guide

This guide takes one person in the band from nothing to a live website that the whole band can edit. Allow about an hour for setup, plus the time it takes to put in your own words and photos.

You need no coding. You will edit one small settings file by hand, once. Everything else is forms.

## Contents

1. [What you get, and what it costs](#1-what-you-get-and-what-it-costs)
2. [Setup, step by step](#2-setup-step-by-step)
3. [Your own domain (optional)](#3-your-own-domain-optional)
4. [Protect your work](#4-protect-your-work)
5. [When something goes wrong](#5-when-something-goes-wrong)
6. [Map of the files](#6-map-of-the-files)
7. [Changing a look, or adding your own](#7-changing-a-look-or-adding-your-own)
8. [Changing the forms](#8-changing-the-forms)

---

## 1. What you get, and what it costs

**The site.** Home, Shows, Music, The Band (with a page for each member), Photos, Gear, Contact, a Press Kit, and Merch. You can hide any page you don't use and add pages of your own. It works on phones first.

**Four looks.** Marquee, Midnight, Porch, and Blackout. Each changes the layout as well as the colours and type, and each comes in eight colours. You pick both in a form and can change them any time.

**Shows that look after themselves.** A show moves from Upcoming to Past the day after it happens, by your band's own clock.

**Editing for the whole band.** Bandmates sign in with their email address and fill in forms. They never see code and need no GitHub account.

**The four moving parts**

| Part | What it does | Cost |
|---|---|---|
| GitHub | Keeps the site's files and every change ever made to them | Free |
| GitHub Pages | Turns those files into the website and hosts it | Free for a public repository |
| Pages CMS | The forms you edit in, at app.pagescms.org | Free plan |
| Your own domain | An address like yourband.com instead of a github.io one | Optional; you pay a domain seller yearly |

Your site's files are public on GitHub. That is fine for a band website, since everything in them is on the site anyway. Don't put anything private in the forms.

---

## 2. Setup, step by step

### Gather these first

- [ ] The band's name as you want it written, and one line about how you sound.
- [ ] A logo, if you have one. A PNG with a see-through background works best.
- [ ] One wide photo of the band for the home page.
- [ ] Each member's name, what they play, and a photo.
- [ ] Your upcoming shows.
- [ ] Links: Bandcamp, YouTube, Instagram, Facebook, and anything else you use.
- [ ] A band email address for booking.
- [ ] The email address each bandmate actually checks.

### Step 1. Make a GitHub account

Go to <https://github.com/signup> and make a free account. Consider making one for the band, named after the band, instead of using a personal one: the username becomes part of your site's address, and a band account is easy to hand over later.

Turn on two-factor sign-in when GitHub offers it.

### Step 2. Copy the starter

1. Sign in to GitHub and open the starter's page.
2. Click **Use this template**, then **Create a new repository**.
3. **Owner:** your account. **Repository name:** pick one of these.
   - `USERNAME.github.io`, with your GitHub username in place of `USERNAME`, all lower case. Your site will be at `https://USERNAME.github.io`. This is the simplest choice.
   - Any other name, such as `site`. Your site will be at `https://USERNAME.github.io/site/`.
4. Choose **Public**.
5. Click **Create repository**.

### Step 3. Turn on GitHub Pages

1. In your new repository, open **Settings**, then **Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**. Don't choose "Deploy from a branch".
3. Open the **Actions** tab. If it says workflows are disabled, click the button to enable them.
4. If you see a failed "Build and publish site" run, that's expected: it ran before Pages was on. You will start a new one in the next step.

### Step 4. Edit the one settings file

1. In the repository, click the file `_config.yml`, then the pencil icon.
2. Change these three lines:
   - `url:` to `https://USERNAME.github.io`, with no slash at the end.
   - `baseurl:` to `""` if you named the repository `USERNAME.github.io`, or to `/NAME` if you gave it another name (for a repository called `site`, that is `/site`).
   - `timezone:` to your band's time zone, such as `America/Chicago` or `Europe/London`. The file has a link to the full list.
3. Click **Commit changes**.

That save starts a build. Open the **Actions** tab and wait about two minutes for a green tick. Your site is now live at your address, showing the made-up sample band.

### Step 5. Connect Pages CMS

1. Go to <https://app.pagescms.org> and choose to sign in with GitHub. Approve the sign-in.
2. When asked, install the Pages CMS app on your account. Give it access to only your site's repository.
3. Back in Pages CMS, open your repository. The menu lists the forms: Shows, Videos, Releases, Photos, Members, Pages, Press kit, Wording, and Settings.

If Pages CMS says the configuration is invalid, see [section 5](#5-when-something-goes-wrong).

### Step 6. Fill in Settings

Open **Settings** and work down the form.

1. **Band name.**
2. **Look.** Pick one. You can change it later, so don't agonise.
3. **Colour.** Leave it on "The look's own colour" to start.
4. **A few lines about the band**, tagline, and hometown.
5. **Band email** and the note for venues.
6. **Logo** and the **big photo** for the home page. Each must be under 3 MB.
7. Your links. Leave any box empty and that link doesn't show.
8. Tap **Save**, wait two minutes, and reload your site.

Try each look now. Change **Look**, Save, wait, and reload. Settle on one once your own photo and logo are in, since they change how each look feels.

### Step 7. Replace the sample content

Everything in the sample is made up. Replace it all.

- **Members:** open each sample member and change it to a real one, or delete it and add your own. The file name of a new member comes from the name you type.
- **Shows:** delete the sample shows and add yours. The samples are dated far in the future so they stay under Upcoming until you remove them.
- **Releases** and **Videos:** replace the samples. For a Bandcamp player, open the release on Bandcamp, choose Share / Embed, then Embed this album, and paste the code into the **Bandcamp player** box.
- **Photos:** delete the sample set and add your own.
- **Pages:** open each page and rewrite its text. Untick **Show this page in the menu** for pages you don't want, such as Gear.
- **Press kit:** fill it in if you want the Press Kit page, then tick its menu box under Pages.

The sample pictures are files named `sample-…` in the `photos` folders. Once nothing uses them, you can delete them in Pages CMS under Media, or leave them.

### Step 8. Invite your bandmates

1. In Pages CMS, open your site's collaborators list and invite each bandmate by email. Use the address they really check.
2. Open [BANDMATES.md](BANDMATES.md), fill in the three blanks at the top, and send it to them. To make a PDF, open it on GitHub and print the page to PDF.

Things that go wrong most often:

- The invitation link in the email stops working after a day. They don't need it. They can go to app.pagescms.org, type the invited address, and sign in with the code it emails them.
- They must sign in with exactly the address you invited.
- The address is **app**.pagescms.org. Phones like to change it to "apps".

### Step 9. Check it on a phone

Open your site on a phone. Tap through every page. Add a test show from your phone, wait two minutes, and check it appears.

---

## 3. Your own domain (optional)

1. Buy a domain from any domain seller.
2. In your repository, open **Settings**, then **Pages**, and type the domain under **Custom domain**. Follow GitHub's instructions for the records to add at your domain seller: <https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site>
3. Edit `_config.yml` again: set `url:` to `https://yourdomain` and `baseurl:` to `""`.
4. Tick **Enforce HTTPS** once GitHub offers it. That can take up to a day.

---

## 4. Protect your work

Five minutes, and worth it.

1. **Settings → Rules → Rulesets → New branch ruleset:** target the default branch, and turn on **Restrict deletions** and **Block force pushes**. Don't require pull requests, or saves from Pages CMS will be blocked.
2. Make sure two-factor sign-in is on for the GitHub account.
3. If the band shares one GitHub account, keep its password and recovery codes somewhere more than one member can reach.

The kit already asks GitHub (in `.github/dependabot.yml`) to open a pull request once a month when one of the build tools has an update. Merge those when their check is green.

---

## 5. When something goes wrong

| What you see | Likely cause | Fix |
|---|---|---|
| The site looks unstyled, or pictures are missing | `url` or `baseurl` in `_config.yml` doesn't match your address | Recheck step 4. For `https://USERNAME.github.io/site/`, `baseurl` is `/site` |
| A red ✗ in the Actions tab | The last save broke the build. The site stays on the last good version | Click the red run to read the error. It names the file. Undo the last change to that file |
| "Build and publish" never runs | Pages isn't set to GitHub Actions, or workflows are disabled | Recheck step 3 |
| Pages CMS says the configuration is invalid | `.pages.yml` was edited and has a mistake, or Pages CMS changed its rules | Undo the last change to `.pages.yml`. If you didn't change it, check the starter's page for an updated copy |
| A show is in the wrong list around midnight | The time zone is wrong | Fix `timezone` in `_config.yml` |
| A photo upload fails with error 413 | The photo is over 3 MB | Upload a smaller copy |
| A link button doesn't appear | The link doesn't start with `https://` | Paste the whole address, starting with `https://` |
| The Bandcamp player doesn't appear | The box needs Bandcamp's embed code, or its album number | Paste the embed code again |
| A video shows as a plain link | The link isn't a YouTube video link | On YouTube, tap Share, then Copy, and paste that |
| A change isn't on the site | It takes about two minutes, and browsers keep old copies | Wait, then reload. Try a private window |

**Undoing a change.** Every save is kept. In the repository, open **Commits**, find the save, and use **Revert**. Or open the form and change it back.

---

## 6. Map of the files

You rarely need these. They are here for the day you do.

| File or folder | What it is |
|---|---|
| `_config.yml` | The site's address and time zone. The one file edited by hand |
| `.pages.yml` | Builds the forms in Pages CMS |
| `_data/settings.yml` | What the Settings form saves |
| `_data/words.yml` | What the Wording form saves |
| `_data/videos.yml`, `releases.yml`, `photos.yml`, `press.yml` | What those forms save |
| `_gigs/` | One file per show |
| `_members/` | One file per member |
| `pages/` | One file per page in the menu |
| `photos/` | Uploaded pictures: `site`, `members`, `gear`, and `band` |
| `_layouts/`, `_includes/` | The page designs |
| `assets/css/site.css` | All the styling, including the four looks |
| `assets/js/site.js` | The phone menu, moving past shows, and the video player |
| `assets/fonts/` | The typefaces, shipped with the site |
| `.github/workflows/` | The jobs that build and publish the site |
| `_tools/` | Checks and tests for people who change the code |

Words typed into forms are always treated as plain text, and links are checked before they are used. A stray `<` or a pasted script can't break a page.

---

## 7. Changing a look, or adding your own

All four looks are in `assets/css/site.css`.

**To adjust a look**, find its block near the top (it starts `html[data-look="marquee"]`, and so on). The lines there set its colours, fonts, corner rounding, and border weight:

```css
html[data-look="porch"] {
  --bg: #F7F2E8;      /* page background */
  --fg: #2B2620;      /* text */
  --muted: #6B6257;   /* quiet text */
  --surface: #FFFFFF; /* boxes */
  ...
}
```

The layout rules for each look are further down, under a heading with its name.

**To change the eight colours**, edit the `--a-deep` and `--a-bright` pairs just above. Light looks use the deep shade with white text on it; dark looks use the bright shade with black text on it.

**To add a fifth look:**

1. Copy one look's colour block and its layout section in `site.css`, and give the copy a new name.
2. Add the name to the list in `_includes/look.html`.
3. Add it to the **Look** choices in `.pages.yml`.
4. Run `python3 _tools/check_kit.py`. It checks that all three places agree and that every colour pair is readable.

Then run `_tools/browser_tests.py` if you can. It opens every page in every look at seven screen widths.

---

## 8. Changing the forms

`.pages.yml` describes every form. Each form has a `name`, a `label`, a `path` to the file or folder it saves to, and a list of `fields`.

**To add a box to a form**, copy a nearby field and change its `name` and `label`:

```yaml
      - name: drum_tech
        label: Drum tech
        type: string
```

The new box saves its value straight away. To show the value on the site, a template in `_layouts` has to print it, for example `{{ page.drum_tech | escape }}`. Always keep `| escape` on anything typed into a form.

Pages CMS is strict about this file: one mistake marks the whole configuration invalid, and the forms stop loading until it is fixed. Change one thing at a time, and check Pages CMS after each save. Its documentation is at <https://pagescms.org/docs>.
