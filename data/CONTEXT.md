# data - the lists the app shows

One job: hold every exercise, every combo workout, the levels and the walking paces as plain data. Screens only read these files.

## Inputs
- Working (this run): the request, naming the exercise or workout to add or change
- Reference (every run): `exercises.js`
- Reference (every run): `workouts.js`
- Reference (only when building a parked workout): `posture-reset.md`, `loosen-up.md`. Plans to build later: the exercises, the workout and the timer changes, ready to paste. The app never reads them.
- Reference (only when choosing a new exercise): `movekit-exercises.md`, a catalogue of 711 exercises with their muscles and equipment. Search it for a name; do not read it whole. The app never reads it.
- Reference (only when building a parked workout): `posture-reset.md`, `loosen-up.md`. Plans to build later: the exercises, the workout and the timer changes, ready to paste. The app never reads them.

Do NOT load: `vendor/`, `assets/`, the specs in `features/`.

## Process
1. Add or change one entry. Keep the shape of the entries around it; the comment at the top of each file explains the fields.
2. A new exercise starts with `clip: null`. Its animation is added by [tools](../tools/CONTEXT.md), which then sets the clip name, the `camera` and any `props`.
3. A workout may only name exercise ids that exist in `exercises.js`.
4. Run `node data/check.mjs`.

## Outputs
- `exercises.js`, `workouts.js`
- `check.md`, written by the command above

## Check
`node data/check.mjs` writes `check.md`, first line `pass` or `fail: <why>`. On a fail, fix the data and run it again.
