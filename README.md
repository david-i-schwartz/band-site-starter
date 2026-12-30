# Band website starter

A free website for a band: shows, music, members, photos, gear, a press kit, and contact, in one of four looks. You and your bandmates edit it in web forms (Pages CMS). GitHub builds and hosts it. Shows move from Upcoming to Past by themselves.

**See it first:** the [live demo](https://david-i-schwartz.github.io/band-site-starter/) is this kit exactly as you get it, with its made-up sample band.

**Setting it up for the first time?** Read **[docs/GUIDE.md](docs/GUIDE.md)**. It goes from making a GitHub account to your first edit.

**Handing the site to bandmates?** Send them **[docs/BANDMATES.md](docs/BANDMATES.md)**. It assumes they have never seen any of this.

Everything on the site when you first copy it is made up: the band, its members, its shows, and its pictures. Replace all of it.

---

## To change anything

1. Go to **[app.pagescms.org](https://app.pagescms.org)** and sign in.
2. Open this repository.
3. Pick what you want to change from the menu. Fill in the boxes. Tap **Save**.
4. Wait about two minutes, then reload the site.

## Everyday jobs

| I want to… | Go to | Then |
|---|---|---|
| Add a show | **Shows** | Add an entry: date and venue are the only boxes you must fill. It shows under Upcoming and as Next show on the home page, and moves to Past the day after. |
| Cancel or change a show | **Shows** | Open it, edit or delete it, Save. |
| Add a video | **Videos** | Title and the YouTube link (Share, then Copy). The newest one also shows on the home page. |
| Add a record | **Releases** | Title, year, and a link. Paste Bandcamp's embed code to get a player. |
| Add photos | **Photos** | Add a set, name it, and upload several pictures at once. |
| Edit a member's bio, photo, or gear | **Members** | Open the member, edit, Save. |
| Add or remove a member | **Members** | Add an entry, or open one and delete it. Any number of members works, from one up. |
| Change the look or the colour | **Settings** | Pick a **Look** and a **Colour**, Save. |
| Change the band name, logo, links, or email | **Settings** | Leave a box empty and that part just doesn't show. |
| Hide a page you don't use | **Pages** | Open the page and untick **Show this page in the menu**. |
| Switch on the Press Kit page | **Pages**, then **Press kit** | Tick **Show this page in the menu** on Press Kit, then fill in the Press kit form. |
| Add a page of your own | **Pages** | Add an entry, give it a title and text, and tick the menu box. |
| Change a heading or a button's words | **Wording** | Boxes are grouped by page. Empty a box to get the built-in words back. |

## The four looks

| Look | Feel | Good for |
|---|---|---|
| **Marquee** | Gig poster: cream paper, slab lettering, shows as ticket stubs | Rock, pop, and cover bands |
| **Midnight** | Clean and modern: blue-black, one bright colour, shows as a table | Indie and electronic |
| **Porch** | Warm and handmade: off-white, serif type, one centred column | Folk, country, and acoustic |
| **Blackout** | Stark and loud: black and white, block capitals, the name fills the screen | Metal, punk, and hardcore |

Each look has its own colour, and you can swap it for any of eight. Every look and colour pair is checked for readable contrast.

## Tips

- Photos must be under 3 MB each. Phone photos are usually fine; a bigger one fails to upload with error 413.
- Pages CMS saves every change in the repository's history, so anything can be undone.
- If a save doesn't show up after five minutes, open the repository's **Actions** tab. A red ✗ means the build failed; click it to see why (see "When something goes wrong" in the guide).
- The site loads nothing from other websites except the Bandcamp and YouTube players you add yourself.

## For people who edit the code

- `_tools/check_kit.py` runs quick checks with plain Python: colour contrast, the list of looks, and the forms file. It also runs on every branch and pull request.
- `_tools/browser_tests.py` runs the slower tests in a real browser: every page in every look at seven widths, a hostile-content test, and the show-date tests. The top of the file says what it needs.
- The looks live in `assets/css/site.css`, one block each. `docs/GUIDE.md` explains how to change one or add a fifth.

## Licence

MIT (see [LICENSE](LICENSE)). The site you make from this kit is yours. The fonts in `assets/fonts` have their own open licence (see [assets/fonts/LICENSES.md](assets/fonts/LICENSES.md)).
