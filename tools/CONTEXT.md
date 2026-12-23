# tools - build the 3D model

One job: build `assets/human.glb` (the body, one clip per exercise, the muscle zones) from `build_model.py`.

## Inputs
- Working (this run): `../data/exercises.js` (the exercise's entry: which muscle zones it names)
- Reference (every run): `build_model.py`

Do NOT load: `vendor/`, `assets/human.glb` (it is binary), the specs in `features/`.

## Process
To add an exercise's animation:
1. Read the exercise's entry: the zone names under `main` and `help`.
2. In `build_model.py`, add a pose function and a `clip(...)` call, add any zone missing from `MUSCLES`, and add a line for its check pictures.
3. Build, from the workspace root:
   `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --python tools/build_model.py -- tools/check`
4. Look at the pictures in `tools/check/`. Feet and hands that should stay planted do, joints bend the right way, red sits on the right muscles. If not, fix the pose and build again.
5. Set the exercise's `clip` in `../data/exercises.js` to the new clip name, then run `node data/check.mjs`.

Blender needs the MPFB add-on. Hands and feet are placed by the script's own maths (`plant`), not by Blender's solver, which bent the knees backward.

## Outputs
- `../assets/human.glb`, generated; never edit by hand
- `check/*.png`, check pictures; not committed

## Check
The owner opens the pictures in `tools/check/` and approves the pose and the muscle zones.
