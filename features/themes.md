---
description: Three layouts (Tabs, Rows, Tiles), each in light and dark colours, on a screen that does not scroll
status: building
---
# Themes

Built so far: everything under "What the user sees", in `index.html`. Waiting for the owner to try it on a phone.

## What the user sees
- A palette button at the top right. It opens a small "Look" window with two choices: the layout and the colours.
- Three layouts. All three show the same parts; only the way to move between them changes:
  - **Tabs**: a bar at the bottom with Exercises, Combos and Walk. Steps, Why and Sets are three tabs under the figure.
  - **Rows**: the same three places as tabs at the top. Steps, Why and Sets are rows that fold open, one at a time.
  - **Tiles**: a home screen with a picture tile per exercise, a card per combo and a walk card. A back arrow returns to it.
- Two colour sets for each layout: Light and Dark.
- A new user gets Tabs. The colours follow the phone's own light or dark setting until Light or Dark is picked in Look. The choice is still there on the next visit.
- Every screen fits a phone screen without scrolling the page. What does not fit is folded away (History, Earlier days) or sits behind a tab.

## Data it uses
- Saved on the phone: `theme` (the layout) and `mode` (light or dark).
- The pictures on the tiles are taken from the 3D model when the app opens; they are not stored files.
- Icons, colours and sizes come from three free libraries in `vendor/`: Lucide (icons), Radix Colors and Open Props.

## Done when
- [ ] The Look window switches between Tabs, Rows and Tiles, and between Light and Dark, at once.
- [ ] A first visit shows Tabs, in Light on a light phone and in Dark on a dark phone; after a reload the last choice is back.
- [ ] In all six combinations the exercise, combo and walk screens fit a 360 px wide phone without scrolling the page.
- [ ] In all six combinations every text is easy to read against its background.

## Decided
- The colours follow the phone's own light or dark setting on a first visit: yes (owner, 2026-12-24). Before that a first visit was always Light.
