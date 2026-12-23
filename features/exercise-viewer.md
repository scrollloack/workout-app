---
description: Shows one exercise as a 3D animation with its working muscles, steps and a biomechanics tip
status: building
---
# Exercise viewer

Built so far: the air squat plays in `index.html`. The other three exercises have data but no animation.

## What the user sees
- The 3D figure doing the exercise in a loop. Drag rotates it, pinch or scroll zooms.
- Main muscles in red, helping muscles in light red, with both named under the figure.
- A Play / Pause button. It starts paused when the phone has animations turned off.
- The numbered steps and one "Why" tip.
- For an exercise with no animation yet: the steps and tip, and a note in place of the figure.

## Data it uses
- One entry of [exercises.js](../data/exercises.js), and the clip and muscle zones in `assets/human.glb` built by [tools](../tools/CONTEXT.md).

## Done when
- [x] Air squat plays with quads and glutes in red.
- [ ] The viewer shows whichever exercise it is given, not only the first one.
- [ ] Push-up, pull-up and sit-up each have a clip and their muscle zones.
- [ ] An exercise with no clip shows its steps and tip with a note, and no error.
