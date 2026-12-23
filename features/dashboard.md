---
description: Home screen with dropdowns for single exercises, combo workouts and the level
status: building
---
# Dashboard

## What the user sees
- A dropdown "Exercise" listing every exercise, in the order of the data file. An exercise with no animation yet is listed with "(animation coming)".
- A dropdown "Combo workout" listing every combo.
- A dropdown "Level": Beginner, Mid, Advanced. It scales the minutes and reps of combo workouts; the exercises themselves stay the same.
- Picking an exercise opens the [exercise viewer](exercise-viewer.md). The [set tracker](set-tracker.md) sits under it.
- Picking a combo shows its plan and the timer of the [combo screen](combo-workouts.md).
- Only one is open at a time: picking from one dropdown clears the other, and the walk timer clears both.
- The last choice and the level are still selected on the next visit.
- A "Walk timer" button that opens the [walk timer](walk-timer.md). It is dark while the walk timer is open.

## Data it uses
- [exercises.js](../data/exercises.js) and [workouts.js](../data/workouts.js), which also holds the levels. The last choice and the level are saved on the phone.

## Done when
- [ ] All three dropdowns are filled from the data files; no exercise, workout or level name is typed into the page.
- [ ] Picking an exercise shows its viewer; picking a combo shows its plan, scaled to the level.
- [ ] It works with the keyboard only, and on a phone screen 360 px wide.
- [ ] After a reload, the last choice and the level are selected again.
