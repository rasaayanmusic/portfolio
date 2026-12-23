# Chirag Anand — Selected Work

Live site: **https://rasaayanmusic.github.io/portfolio/**

A beige, light-toned "Gallery Paper" portfolio. Photos are organised by sector, never cropped, and tagged in one data file. No client, venue or person names appear anywhere — only sectors and generic descriptions.

## What is in this folder

| Path | What it is |
| --- | --- |
| `index.html` | The website (gallery, sector filters, film, playable links, contact, lightbox). |
| `photos.js` | The single data file. Every photo and link on the site comes from here. |
| `assets/` | Curated, web-sized photos (`live-01.jpg`, `eat-01.jpg`, …). |
| `film/wellness-film.mp4` | Vertical wellness short film (25 s, 1080 × 1920). |
| `src/print.html` | Source for the A4 landscape PDF (`portfolio.pdf`). |
| `portfolio.pdf` | Print / email version of the same work (10 pages, clickable links). |
| `.github/workflows/pages.yml` | Auto-publishes the folder to GitHub Pages on every push to `main`. |

## The six sectors

| id | Name | Count |
| --- | --- | --- |
| `live` | Live events | 5 |
| `eat` | Food & drink | 9 |
| `space` | Venues & spaces | 4 |
| `people` | People & craft | 7 |
| `detail` | Details & products | 2 |
| `wellness` | Wellness & movement | 4 |

## Add a new photo (2 steps)

1. Put the edited image in `assets/`. Keep it under ~1600 px on the long side and JPEG quality ~80 so the site stays fast. Use a lowercase hyphenated name such as `eat-10.jpg`.
2. Open `photos.js` and add one line inside `photos: [ … ]`:

```js
{ file: "eat-10.jpg", sector: "eat", title: "Breakfast plate", alt: "Describe the photo for screen readers" },
```

- `sector` must be one of `live`, `eat`, `space`, `people`, `detail`, `wellness`.
- No `ratio` needed — the site reads the image's real shape on load and lays out the columns to fit. (Adding `ratio: width/height` makes the first paint even smoother.)
- Keep titles/alt text generic: **no client, venue, city or person names**.
- The gallery, filters, counts, lightbox and hero index all update automatically.

New to a new sector? Add it to `sectors` first, e.g.:

```js
{ id: "fashion", name: "Fashion & styling", label: "Fashion & styling" },
```

## Add a playable link

Inside `links: [ … ]` in `photos.js`, add:

```js
{ group: "food", title: "New reel", meta: "Dec 2026", url: "https://www.instagram.com/…" },
```

- `group` is `live`, `food` or `music` (the three headings in the Links section).
- Every link opens in a new tab. Labels stay generic — no names.

## Update the PDF

`src/print.html` is a hand-set A4 landscape layout (10 pages: cover, 6 sector pages, playable links, contact). After changing photos or copy, rebuild with Chrome:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="portfolio.pdf" \
  "file:///$(pwd)/src/print.html"
```

The image paths inside `src/print.html` point to `../assets/…`, so keep `src/` where it is.

## Publish

Push to `main`; GitHub Actions deploys the folder to Pages.

```bash
git add -A && git commit -m "Add new work" && git push
```

Remote: `git@github.com:rasaayanmusic/portfolio.git` (SSH key `~/.ssh/id_ed25519_secondbrain_rasaayanmusic`).

## Local preview

Double-click `index.html`, or run `python3 -m http.server 8000` in this folder and open `http://localhost:8000`.
