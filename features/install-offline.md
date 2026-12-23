---
description: Makes the app installable on an Android home screen, usable offline, and live on GitHub Pages
status: planned
---
# Install and offline

Built last, when the other parts are done.

## What the user sees
- In Chrome on Android: "Install app". After that, an icon on the home screen that opens the app full screen.
- The app opens and works with no internet after the first visit.

## Data it uses
- A `manifest.json`, the app icons, and a service worker that keeps `index.html`, `data/`, `vendor/` and `assets/` on the phone.

## Done when
- [ ] The repository is public and GitHub Pages serves it.
- [ ] Chrome on a real Android phone offers the install, and the installed app opens full screen.
- [ ] With the phone in airplane mode, the app still opens and plays an exercise.
- [ ] A new version reaches the phone on the next visit with internet.
