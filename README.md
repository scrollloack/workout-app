# Workout app

A workout app for the phone that shows you *how* to do each exercise, not only what to do.

Every exercise plays as a 3D animation you can rotate, with the working muscles in red, three short steps, and one biomechanics tip that explains why the position matters. It is made for beginner, mid and advanced users, and for days when time is short.

It is a plain web page: HTML, CSS and JavaScript with [three.js](https://threejs.org). There is no server, no account and no tracking. Everything you log stays on your own phone.

## Features

| Part | What it does | State |
|---|---|---|
| Dashboard | Pick an exercise, a combo workout and your level | works |
| Exercise viewer | 3D animation, main and helping muscles, steps, "Why" tip | works: air squat, push-up, pull-up, sit-up |
| Combo workouts | Cindy, Chelsea and Angie with the right timer, scaled to your level, results kept in a history | works, not yet tried on a phone |
| Set tracker | Log sets and reps for each exercise, with a history by day | works, not yet tried on a phone |
| Walk timer | Time a walk and estimate the steps from the minutes walked | works, not yet tried on a phone |
| Install and offline | Add to the home screen, use without internet | planned |

The live state of every part is in [features/_index.md](features/_index.md).

### The combo workouts

| Name | How it runs | One round |
|---|---|---|
| Cindy | As many rounds as possible in 20 minutes | 5 pull-ups, 10 push-ups, 15 air squats |
| Chelsea | One round at the start of every minute, for 30 minutes | 5 pull-ups, 10 push-ups, 15 air squats |
| Angie | Once, as fast as you can | 100 pull-ups, 100 push-ups, 100 sit-ups, 100 air squats |

These are the Advanced numbers. Mid uses three quarters of the minutes and reps, Beginner uses half.

## Requirements

To run the app you need only:

- a current browser (Chrome, Edge, Firefox or Safari);
- any program that serves a folder over HTTP. The steps below use Python 3, which many computers already have.

To change the app you may also need:

- [Node.js](https://nodejs.org) 18 or newer, for the data check;
- [Blender](https://www.blender.org) 5.3 with the free [MPFB](https://static.makehumancommunity.org/mpfb.html) add-on, only to rebuild the 3D model.

There is nothing to compile and no packages to install.

## Installation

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

### On a phone

Installing to the home screen and offline use are not built yet. Until then, the phone can open the app from your computer when both are on the same Wi-Fi: start the server with `python -m http.server 3000 --bind 0.0.0.0` and open `http://<your computer's IP address>:3000` on the phone.

## How to use it

- **Exercise**: choose one from the first dropdown. Drag the figure to rotate it, pinch or scroll to zoom, and use Play / Pause.
- **Sets**: under an exercise, type your reps and tap "Add set". Today's sets and their total show at once; earlier days are listed below.
- **Combo workout**: choose one from the second dropdown and set your level. Tap Start. Tap "+1 round" after each round of Cindy, and Finish at the end. The result is added to the history under the timer.
- **Walk timer**: tap the "Walk timer" button, then Start. Stop saves the walk. Pick your pace (Stroll, Walk, Brisk walk, Jog or Run) and change it when you speed up or slow down. The steps are an estimate from the time and the pace, not a real count.
- Tap a movement in a combo to see its animation. "Back to the timer" returns to the running clock.
- The timer keeps correct time while the screen is locked.

### Your data

Results, the running timer and your settings are saved in the browser's storage on your device. Nothing is sent anywhere. Clearing the browser's site data for the app erases them.

## Project layout

```
index.html      the app page
data/           the exercises and combo workouts the app lists
assets/         human.glb, the 3D body with its animations (generated)
tools/          the Blender script that builds human.glb
vendor/three/   three.js, copied in so there is no build step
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
```

The first finds broken links between the documents; the second rebuilds `features/_index.md`.

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) has the rules and the checks to run. The short version: no build step, no new dependencies, and write so a beginner can follow.

## Licence and credits

The app's own code and data are under the [MIT licence](LICENSE).

- `vendor/three/` is [three.js](https://threejs.org), MIT licence; see [vendor/three/LICENSE](vendor/three/LICENSE).
- The body in `assets/human.glb` is generated with [MPFB](https://static.makehumancommunity.org/mpfb.html) (MakeHuman), whose human assets are released as CC0. The poses and muscle zones are made by this project's own script.

## Disclaimer

This app gives general exercise information, not medical advice. Stop if something hurts, and ask a doctor before starting if you have an injury or a health condition.
