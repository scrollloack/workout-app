# Workout app - how the app fits together

The flow in one line: the dashboard picks an exercise or a combo workout from `data/`, the viewer plays its clip from `assets/human.glb`, and the trackers save what was done on the phone.

## Parts, in build order

| Order | Part | Job | Spec |
|---|---|---|---|
| 1 | Dashboard | choose an exercise or a combo | [dashboard](features/dashboard.md) |
| 2 | Exercise viewer | 3D clip, muscles, steps, tip | [exercise-viewer](features/exercise-viewer.md) |
| 3 | Combo workouts | Cindy, Chelsea, Angie with a timer | [combo-workouts](features/combo-workouts.md) |
| 4 | Set tracker | log sets and reps | [set-tracker](features/set-tracker.md) |
| 5 | Walk timer | time a walk, estimate steps | [walk-timer](features/walk-timer.md) |
| 6 | Install and offline | home-screen install, GitHub Pages | [install-offline](features/install-offline.md) |
| 7 | Themes | three layouts, light and dark | [themes](features/themes.md) |

Each part's status is the `status:` line in its own spec. [features/_index.md](features/_index.md) lists them all and is generated, never hand-edited.

## What is stable and what is made

- Factory (stable): `vendor/`, `_templates/`, `tools/build_model.py`.
- Product (rebuilt): `assets/human.glb`, and the page GitHub Pages serves.
- What a user logs (sets, walks, results) is saved on their phone only. It never enters this repository.
