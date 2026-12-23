---
description: Logs sets and reps for the chosen exercise and keeps a history by day
status: building
---
# Set tracker

Built so far: everything under "What the user sees", in `index.html`. Waiting for the owner to try it on a phone.

## What the user sees
- In the "Sets" section of the [exercise viewer](exercise-viewer.md): the reps with a minus and a plus button, and an "Add set" button. The number can also be typed.
- Today's sets for this exercise, with their total, and a way to remove the last one.
- A history of earlier days for this exercise, newest first, up to 30 days. It is folded under "Earlier days" until tapped.
- The reps field starts at the reps of the last set, so repeating a set is one tap.

## Data it uses
- The exercise id from [exercises.js](../data/exercises.js). Sets are saved on the phone as `sets`, oldest first: the exercise id, the time and the reps.

## Done when
- [ ] Adding a set shows it at once and it is still there after a reload.
- [ ] Each exercise keeps its own sets.
- [ ] The last set can be removed.
- [ ] Earlier days are listed, newest first.

## Decided
- No weight per set for now: all four exercises are bodyweight.
- No backup in this part. Data is lost if the browser data is cleared; an "Export" button that saves everything to a file comes later as its own part.
