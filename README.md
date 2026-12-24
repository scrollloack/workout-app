# Workout app

A workout app for the phone that shows you *how* to do each exercise, not only what to do.

Every exercise plays as a 3D animation you can rotate, with the working muscles in red, three short steps, and one biomechanics tip that explains why the position matters. It is made for beginner, mid and advanced users, and for days when time is short.

It is a plain web page: HTML, CSS and JavaScript with [three.js](https://threejs.org) for the 3D figure. There is no server, no account and no tracking. Everything you log stays on your own phone.

## Features

| Part | What it does | State |
|---|---|---|
| Dashboard | Pick an exercise, a combo workout, the walk timer and your level | works |
| Themes | Three layouts (Tabs, Rows, Tiles), each in light and dark, on a screen that does not scroll | works, not yet tried on a phone |
| Exercise viewer | 3D animation, main and helping muscles, steps, "Why" tip | works: air squat, push-up, pull-up, sit-up |
| Combo workouts | Cindy, Chelsea and Angie with the right timer, scaled to your level, results kept in a history | works, not yet tried on a phone |
| Set tracker | Log sets and reps for each exercise, with a history by day | works, not yet tried on a phone |
| Walk timer | Time a walk and estimate the steps from the minutes walked | works, not yet tried on a phone |
| Install and offline | Add to the home screen, use without internet | live on GitHub Pages, install not yet tried on a phone |

The live state of every part is in [features/_index.md](features/_index.md).

### The combo workouts

| Name | How it runs | One round |
|---|---|---|
| Cindy | As many rounds as possible in 20 minutes | 5 pull-ups, 10 push-ups, 15 air squats |
| Chelsea | One round at the start of every minute, for 30 minutes | 5 pull-ups, 10 push-ups, 15 air squats |
| Angie | Once, as fast as you can | 100 pull-ups, 100 push-ups, 100 sit-ups, 100 air squats |

These are the Advanced numbers. Mid uses three quarters of the minutes and reps, Beginner uses half.

## Install on Android

1. Open https://scrollloack.github.io/workout-app/ in Chrome on the phone.
2. Tap the menu (three dots), then **Add to Home screen**, then **Install**.
3. Open **Workout** from the home screen.

After that first visit the app is stored on the phone and works without internet. What you log is stored on the phone too, so clearing Chrome's site data erases it.

On a computer or an iPhone, open the same address in a current browser (Chrome, Edge, Firefox or Safari).

## Run it on a computer

This is only for changing the app. To use it, follow "Install on Android" above.

You need Python 3, or any other program that serves a folder over HTTP. To change the app you may also need:

- [Node.js](https://nodejs.org) 18 or newer, for the data check;
- [Blender](https://www.blender.org) 5.3 with the free [MPFB](https://static.makehumancommunity.org/mpfb.html) add-on, only to rebuild the 3D model.

There is nothing to compile and no packages to install.

1. Get the code:

   ```
   git clone https://github.com/scrollloack/workout-app.git
   cd workout-app
   ```

2. Serve the folder. A browser refuses to load the 3D model from a file opened by double-click, so this step is needed:

   ```
   python -m http.server 3000
   ```

3. Open <http://localhost:3000> in the browser.

To stop the server, press `Ctrl+C` in the window where it runs. If port 3000 is taken, use another number in both places.

### Try your copy on a phone

To see a change on a phone before it is published, put the phone on the same Wi-Fi as the computer, start the server with `python -m http.server 3000 --bind 0.0.0.0` and open `http://<your computer's IP address>:3000` on the phone. The app runs from that address, but it cannot be installed from it: installing needs the `https` address above.

## How to use it

- **Look**: the palette button at the top right changes the layout (Tabs, Rows or Tiles) and the colours (Light or Dark). The app starts in Tabs, in Light or Dark as your phone is set.
- **Exercise**: open Exercises and tap the exercise name at the top to choose another. Drag the figure to rotate it, pinch or scroll to zoom, and use the Play / Pause button on the picture. "Steps" and "Why" are under the figure.
- **Sets**: open "Sets" under an exercise, set your reps with the minus and plus buttons and tap "Add set". Today's sets and their total show at once; earlier days are folded under "Earlier days".
- **Combo workout**: open Combos, tap the combo name at the top to choose another, and set your level. Tap Start. Tap "+1 round" after each round of Cindy, and Finish at the end. Cancel stops a combo started by mistake and saves nothing. The screen stays on while a combo runs. The result is added to "History" under the timer.
- **Walk timer**: open Walk, then tap Start. Stop saves the walk; Cancel ends it without saving. Pick your pace (Stroll, Walk, Brisk walk, Jog or Run) and change it when you speed up or slow down. The steps are an estimate from the time and the pace, not a real count.
- Tap a movement in a combo to see its animation. A bar at the bottom shows the running clock; tap it to go back.
- The timer keeps correct time while the screen is locked.

### Your data

Results, the running timer and your settings are saved in the browser's storage on your device. Nothing is sent anywhere. Clearing the browser's site data for the app erases them.

## Project layout

```
index.html      the app page
manifest.json   the name and icons a phone uses to install the app
sw.js           the service worker: keeps the files on the phone for use with no internet
icons/          the app icon
data/           the exercises and combo workouts the app lists
assets/         human.glb, the 3D body with its animations (generated)
tools/          the Blender script that builds human.glb
vendor/         the libraries, copied in so there is no build step
features/       one short spec per part of the app, each with its status
_templates/     the blank spec
_tools/         checks on this workspace; not part of the app
```

[AGENTS.md](AGENTS.md) says which file to open for which task, and [CONTEXT.md](CONTEXT.md) shows how the parts fit together.

## Changing the app

**Add or edit an exercise or a combo.** Edit the lists in [data/](data/CONTEXT.md); the comment at the top of each file explains the fields. Then check them:

```
node data/check.mjs
```

It writes `pass`, or what is wrong, to `data/check.md`.

**Add or fix an animation or a muscle zone.** `assets/human.glb` is never edited by hand. It is built by `tools/build_model.py`:

```
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --python tools/build_model.py -- tools/check
```

The script also saves check pictures to `tools/check/`. The steps are in [tools/CONTEXT.md](tools/CONTEXT.md).

**Add a part to the app.** Copy [_templates/feature.md](_templates/feature.md) into `features/`, fill it in, then follow [features/CONTEXT.md](features/CONTEXT.md).

**Check the workspace itself** after moving or renaming files:

```
python -I _tools/links.py
python -I _tools/index.py features
python -I _tools/offline.py
```

The first finds broken links between the documents; the second rebuilds `features/_index.md`; the third checks that `sw.js` lists every file the app needs with no internet.

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) has the rules and the checks to run. The short version: no build step, no new dependencies, and write so a beginner can follow.

## Licence and credits

The app's own code and data are under the [MIT licence](LICENSE).

- `vendor/three/` is [three.js](https://threejs.org), MIT licence; see [vendor/three/LICENSE](vendor/three/LICENSE).
- `vendor/lucide/` holds icons from [Lucide](https://lucide.dev), ISC licence; see [vendor/lucide/LICENSE](vendor/lucide/LICENSE).
- `vendor/radix-colors/` is [Radix Colors](https://www.radix-ui.com/colors), MIT licence; see [vendor/radix-colors/LICENSE](vendor/radix-colors/LICENSE).
- `vendor/open-props/` is [Open Props](https://open-props.style), MIT licence; see [vendor/open-props/LICENSE](vendor/open-props/LICENSE).
- The body in `assets/human.glb` is generated with [MPFB](https://static.makehumancommunity.org/mpfb.html) (MakeHuman), whose human assets are released as CC0. The poses and muscle zones are made by this project's own script.

## Disclaimer

This app gives general exercise information, not medical advice. Stop if something hurts, and ask a doctor before starting if you have an injury or a health condition.
