---
description: Shows one exercise as a 3D animation with its working muscles, steps and a biomechanics tip
status: building
---
# Exercise viewer

Built so far: air squat, push-up, pull-up and sit-up play in `index.html`, each with its own camera. The pull-up shows a bar.

## What the user sees
- The 3D figure doing the exercise in a loop. Drag rotates it, pinch or scroll zooms.
- Main muscles in red, helping muscles in light red, with both named in the corner of the picture.
- A Play / Pause button on the picture. It starts paused when the phone has animations turned off.
- The numbered steps under "Steps" and one tip under "Why". With "Sets" they are three sections; one is open at a time.
- For an exercise with no animation yet: the steps and tip, and a note in place of the figure.

## Data it uses
- One entry of [exercises.js](../data/exercises.js), and the clip and muscle zones in `assets/human.glb` built by [tools](../tools/CONTEXT.md).

## Done when
- [x] Air squat plays with quads and glutes in red.
- [ ] The viewer shows whichever exercise it is given, not only the first one.
- [ ] Push-up, pull-up and sit-up each have a clip and their muscle zones.
- [ ] An exercise with no clip shows its steps and tip with a note, and no error.
