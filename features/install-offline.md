---
description: Makes the app installable on an Android home screen, usable offline, and live on GitHub Pages
status: building
---
# Install and offline

Built last, when the other parts are done.

## What the user sees
- In Chrome on Android: "Install app". After that, an icon on the home screen that opens the app full screen.
- The app opens and works with no internet after the first visit.

## Data it uses
- `manifest.json`: the app's name, its icons and "open full screen", which Chrome reads to offer the install.
- `icons/`: `icon.svg` is the drawing; `icon-192.png` and `icon-512.png` are pictures of it.
- `sw.js`: the service worker. It keeps `index.html`, `data/`, `vendor/`, `assets/` and `icons/` on the phone. It asks the internet first and uses the saved copy only when there is no internet, so a new version needs no extra step.

## How it is checked and rebuilt
- `python -I _tools/offline.py` must print `pass`: it compares the file list in `sw.js` with the folders. Run it after adding, renaming or removing a file the app loads.
- Install and offline work only on `https` or on `localhost`. On the phone that means the GitHub Pages address, not the Wi-Fi address of the computer.
- After changing `icons/icon.svg`, make the two pictures again with Edge, the server running (give `--screenshot` the full path of the file):

  ```
  msedge --headless --hide-scrollbars --window-size=512,512 --screenshot=<folder>\icons\icon-512.png http://localhost:3000/icons/icon.svg
  msedge --headless --hide-scrollbars --window-size=512,512 --force-device-scale-factor=0.375 --screenshot=<folder>\icons\icon-192.png http://localhost:3000/icons/icon.svg
  ```

## Done when
- [ ] The repository is public and GitHub Pages serves it.
- [ ] Chrome on a real Android phone offers the install, and the installed app opens full screen.
- [ ] With the phone in airplane mode, the app still opens and plays an exercise.
- [ ] A new version reaches the phone on the next visit with internet.

## Open questions
- Should the app stop working in the browser after 3 to 5 minutes until it is installed, to save GitHub Pages traffic? Asked by the owner on 2026-12-24. Recommended: no. Measured on the live site: a first visit downloads about 1 MB, so the 100 GB a month covers about 96,000 first visits. A later visit downloads nothing, because the files are already saved on the phone, and playing an animation downloads nothing. An installed app loads from the same address as the browser tab, so forcing the install saves no traffic. It would also lock out iPhone and Firefox users, who cannot install this way.
