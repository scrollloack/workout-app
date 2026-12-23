---
description: The way to choose an exercise, a combo workout, the walk timer and the level
status: building
---
# Dashboard

How it is laid out depends on the layout chosen in [themes](themes.md). What it does is the same in all three.

## What the user sees
- Three places: Exercises, Combos and Walk. In Tabs and Rows they are a bar of three buttons; in Tiles they are the tiles and cards of the home screen.
- In Exercises, the name at the top is a dropdown listing every exercise, in the order of the data file. An exercise with no animation yet is listed with "(animation coming)".
- In Combos, the name at the top is a dropdown listing every combo.
- Level buttons: Beginner, Mid, Advanced. They scale the minutes and reps of combo workouts; the exercises themselves stay the same.
- An exercise opens in the [exercise viewer](exercise-viewer.md), with the [set tracker](set-tracker.md) under it.
- A combo shows its plan and the timer of the [combo screen](combo-workouts.md).
- Walk opens the [walk timer](walk-timer.md).
- Only one place is open at a time. The place, the exercise, the combo and the level are still selected on the next visit.
- While a combo or a walk is running and another place is open, a bar at the bottom shows its name and clock. Tapping it goes back to it.

## Data it uses
- [exercises.js](../data/exercises.js) and [workouts.js](../data/workouts.js), which also holds the levels. The last choice and the level are saved on the phone.

## Done when
- [ ] The exercise list, the combo list and the level buttons are filled from the data files; no exercise, workout or level name is typed into the page.
- [ ] Picking an exercise shows its viewer; picking a combo shows its plan, scaled to the level.
- [ ] It works with the keyboard only, and on a phone screen 360 px wide.
- [ ] After a reload, the last choice and the level are selected again.
