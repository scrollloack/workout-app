# tools - build the 3D model

One job: build `assets/human.glb` (the body, one clip per exercise, the muscle zones) from `build_model.py`.

## Inputs
- Working (this run): `../data/exercises.js` (the exercise's entry: which muscle zones it names)
- Reference (every run): `build_model.py`

Do NOT load: `vendor/`, `assets/human.glb` (it is binary), the specs in `features/`.

## Process
To add an exercise's animation:
1. Read the exercise's entry: the zone names under `main` and `help`.
2. In `build_model.py`, add a pose function, add a line to `BUILD` keyed by the exercise id (that id becomes the clip name) with its check-picture views, and add any zone missing from `MUSCLES`.
3. Build, from the workspace root:
   `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --python tools/build_model.py -- tools/check`
   While tuning one pose, add its id at the end (`... -- tools/check push-up`): faster, pictures only, the model file is not rewritten. Finish with a full build.
4. Look at the pictures in `tools/check/`: `<id>_1.png`, `<id>_2.png`... for each exercise, and `zones_front.png` / `zones_back.png` with every zone in its own colour. The last two pictures of an exercise are close-ups of the left hand. Feet and hands that should stay planted do, hands touch what they hold, joints bend the right way, red sits on the right muscles. If not, fix the pose and build again.
5. In `../data/exercises.js`, set the exercise's `clip` to its id, give it a `camera`, and list any extra object it needs under `props` (the pull-up uses `Bar`). Then run `node data/check.mjs`.

Blender needs the MPFB add-on. Hands and feet are placed by the script's own maths (`reach`, `plant`), not by Blender's solver, which bent the knees backward. Hands are posed by `hold`: it turns the hand, turns the forearm with it, flattens or curls the fingers and can place the thumb. The build stops with a message if a floor exercise floats above the floor or sinks through it, if a bone does not run through the middle of its skin (the skeleton was fitted to another body), or if the fist does not fit the pull-up bar.

## Outputs
- `../assets/human.glb`, generated; never edit by hand
- `check/*.png`, check pictures; not committed

## Check
The owner opens the pictures in `tools/check/` and approves the pose and the muscle zones.
