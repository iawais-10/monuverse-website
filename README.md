# Monuverse website

The marketing and project site for **Monuverse**, the Smart Monument Recognition & Personalized AI Guide App
(BS Software Engineering FYP, The University of Lahore, 2026).

It is a plain static site: seven HTML pages, one stylesheet (`css/styles.css`), one small script (`js/main.js`) and
the images and fonts in `assets/`. There are no frameworks and no build tools to install. Fonts are self-hosted.

```
index.html  about.html  features.html  how-it-works.html  who-its-for.html  team.html  download.html  404.html
css/styles.css     all colour tokens (light + dark) and components
js/main.js         theme toggle, menu, hero slider, reveals, video, copy button
assets/            branding, monuments, guide art, fonts, video poster, screenshots (you add these)
firebase.json      Firebase Hosting config (clean URLs, caching)
sitemap.xml  robots.txt
```

## Editing the site

The HTML pages are generated from `src/` + `partials/` so the header and footer stay identical on every page.
You need Python 3 (and, optionally, `pip install pillow qrcode` for image sizes and the QR code).

1. Change text in `src/*.html`, repeated content (monuments, features) in `content.py`, the header/footer in `partials/`.
2. Fill in the details in **`CONFIG` at the bottom of `content.py`** (APK link, checksum, roles, links, credits).
3. Run:

```bash
python3 build.py            # production pages, clean URLs (/about) — deploy these
python3 build.py --preview  # links end in .html, for opening files locally or with a simple server
```

To preview locally: `python3 build.py --preview && python3 -m http.server 8000`, then open http://localhost:8000.
Run `python3 build.py` (without `--preview`) again before you deploy.

You can also edit the generated `.html` files directly if you prefer, but the next build will overwrite them.

## Swapping in screenshots, the video and the APK link

**Screenshots.** Put PNG/JPG/WebP files in `assets/screenshots/` with these names, then run `python3 build.py`.
Each one automatically replaces its dashed placeholder (portrait phone screenshots, e.g. 1080×2400, work best).

| File | Where it appears |
|---|---|
| `hero.png` | Home hero phone (replaces the illustrated scan screen) |
| `scan.png` | Features → Recognition |
| `guide.png` | Features → AI talking guide |
| `chat.png` | Features → Monument chatbot |
| `guide-settings.png` | Features → Guide styles & voices |
| `explore.png` | Features → Explore Pakistan |
| `near-you.png` | Features → Near You |
| `map.png` | Features → Nearby map |
| `offline-packs.png` | Features → Offline Packs |
| `quiz.png` | Features → Quizzes & badges |
| `saved.png` | Features → Saved & history |
| `recommendations.png` | Features → Recommendations |
| `reminders.png` | Features → Reminders |
| `sign-in.png` | Features → Account & security |
| `dark-theme.png` | Features → Light & dark themes |

Tip: convert to WebP to keep the pages fast, e.g. `cwebp -q 80 scan.png -o scan.webp` (the build picks up `.webp` first).

**Demo video.** Add `assets/video/monuverse-demo.mp4` (H.264, 1280×720 or 1920×1080) and `assets/video/poster.jpg`
(same aspect ratio), then rebuild. The dashed outline and TODO badge disappear automatically. The video only
downloads when someone presses play.

**APK link and checksum.** Upload the APK to a GitHub Release, copy the asset URL into `apk_url` in `content.py`,
put the output of `sha256sum monuverse-1.0.0.apk` into `apk_sha256`, and rebuild.

**Team photos.** Add square photos as `assets/team/awais.webp`, `assets/team/fizza.webp` and
`assets/team/supervisor.webp` (any of webp/png/jpg), and rebuild.

**Site URL.** After creating the Firebase site, set `site_url` in `content.py` to its real URL and rebuild. It is used
for canonical links, social cards, the sitemap and the QR code on the download page.

**Urdu names.** The Urdu font is trimmed to the characters in the monument names. If you add new Urdu text, regenerate it:
`pyftsubset NotoNastaliqUrdu-Regular.ttf --text-file=urdu.txt --layout-features='*' --flavor=woff2 --output-file=assets/fonts/noto-nastaliq-urdu-subset.woff2`

## Deploying to Firebase Hosting (as a separate site)

This keeps the web app (`monuverse-fyp.web.app`) untouched and adds the marketing site next to it in the same
Firebase project.

```bash
npm install -g firebase-tools
firebase login

# 1. In .firebaserc, replace TODO-your-firebase-project-id (twice) with your project ID
#    (the one that hosts monuverse-fyp). Or run: firebase use --add

# 2. Create a new Hosting site in that project (the name becomes <name>.web.app)
firebase hosting:sites:create monuverse-site

# 3. Point the "marketing" deploy target at it (already in .firebaserc; this command does the same)
firebase target:apply hosting marketing monuverse-site

# 4. Build and deploy only this site
python3 build.py
firebase deploy --only hosting:marketing
```

If `monuverse-site` is taken, pick another name and use it in steps 2–3, in `.firebaserc` and in `site_url`.

`firebase.json` turns on clean URLs (`/about` instead of `/about.html`), caches fonts/CSS/JS for a year
(the build adds a version hash to CSS/JS links so updates still show), caches images for 30 days and HTML not at all,
and keeps `src/`, `partials/`, the Python files and the design-direction page out of the deploy.
If you replace an image but keep its file name, visitors may see the old one for up to 30 days. Use a new file name instead.

## Accessibility and performance

- WCAG AA contrast in both themes (checked with axe), keyboard navigation, visible focus rings, skip link,
  alt text, aria-labels on icon buttons, a pausable hero slider, and no animation when reduced motion is requested.
- The theme follows the device setting until the visitor picks one with the moon/sun button; the choice is remembered.
- Lighthouse (mobile) on the preview build: Performance 98–100, Accessibility 100, Best Practices 100, SEO 100.

See `PLACEHOLDERS.md` for everything still to fill in.
