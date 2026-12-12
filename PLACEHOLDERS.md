# Placeholders still to fill

Every placeholder shows on the site with a dashed outline and is marked `TODO` in the code.
Most are filled from one place, `CONFIG` at the bottom of `content.py`, then `python3 build.py`.

## Links and details (in `content.py` → `CONFIG`)

| # | Placeholder | Setting | Shows on |
|---|---|---|---|
| 1 | APK download link (GitHub Release asset URL) | `apk_url` | Download page button |
| 2 | APK SHA-256 checksum | `apk_sha256` | Download page |
| 3 | Real site URL after `firebase hosting:sites:create` | `site_url` | Canonical/OG tags, sitemap, QR code |
| 12 | Monument photo credits (source and licence of the 15 photos) | `photo_credits` | Footer, every page |
| 13 | Privacy policy link (optional) | `privacy_url` | Download FAQ, "Is my data safe?" |

## Files to add (drop in, then rebuild)

| # | File | Shows on |
|---|---|---|
| 14 | `assets/screenshots/hero.png` (optional: the hero already has an illustrated scan screen) | Home hero |
| 15–28 | 14 feature screenshots in `assets/screenshots/`: `scan`, `guide`, `chat`, `guide-settings`, `explore`, `near-you`, `map`, `offline-packs`, `quiz`, `saved`, `recommendations`, `reminders`, `sign-in`, `dark-theme` (.png/.jpg/.webp) | Features page |
| 29 | `assets/video/monuverse-demo.mp4` | Home demo section |
| 30 | `assets/video/poster.jpg` (16:9) | Home demo section |

## Firebase

| # | Placeholder | Where |
|---|---|---|

## Optional

- Official logo SVGs for the tech-stack grid (How It Works). The tiles currently use lettered badges; add files to `assets/tech/` and an `<img>` per tile in `src/how-it-works.html` if you want brand logos. Use each brand's official press-kit files.
- Higher-resolution monument photos (1600px+ wide) for the five hero slides. The supplied photos are 900px wide, so the full-screen hero is a little soft on large monitors.


## Decided (no longer placeholders)

- Team: names, photos, GitHub and LinkedIn are filled; no roles beyond "BS Software Engineering", no contribution highlights, no supervisor (by request).
- Repository: the app repo is private, so no public link is shown.
- Photo credits: the footer line is hidden until `photo_credits` is set.
- Firebase project: `monuverse-fyp` is set in `.firebaserc`.
