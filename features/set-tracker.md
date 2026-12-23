---
description: Logs sets and reps for the chosen exercise and keeps a history by day
status: planned
---
# Set tracker

## What the user sees
- Under the [exercise viewer](exercise-viewer.md): a number field for reps and an "Add set" button.
- Today's sets for this exercise, with their total, and a way to remove the last one.
- A history of earlier days for this exercise.

## Data it uses
- The exercise id from [exercises.js](../data/exercises.js). Sets are saved on the phone.

## Done when
- [ ] Adding a set shows it at once and it is still there after a reload.
- [ ] Each exercise keeps its own sets.
- [ ] The last set can be removed.
- [ ] Earlier days are listed, newest first.

## Decided
- No weight per set for now: all four exercises are bodyweight.
- No backup in this part. Data is lost if the browser data is cleared; an "Export" button that saves everything to a file comes later as its own part.
