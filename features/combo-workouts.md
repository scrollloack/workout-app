---
description: Runs a preset combo workout (Cindy, Chelsea, Angie) with its timer and saves the result
status: planned
---
# Combo workouts

## What the user sees
- The plan of the chosen combo: each movement with its reps, and how the combo is timed.
- The timer that fits the combo's kind:
  - as many rounds as possible: a countdown, and a "+1 round" button;
  - every minute on the minute: a countdown per minute, and the minute number;
  - for time: a stopwatch.
- The plan is scaled to the level chosen on the [dashboard](dashboard.md): minutes and reps only.
- A vibration at each new minute, with a switch to turn it off.
- Start, Pause and Finish buttons.
- Tapping a movement opens it in the [exercise viewer](exercise-viewer.md).
- On Finish, the result (rounds or time) is saved with the date and shown in a short history.

## Data it uses
- [workouts.js](../data/workouts.js) for the plans. Results are saved on the phone.

## Done when
- [ ] Cindy, Chelsea and Angie each show the right plan and the right kind of timer.
- [ ] The timer keeps correct time when the screen is locked and reopened.
- [ ] A finished workout appears in the history after a reload.
- [ ] The phone vibrates at each new minute, and not when the switch is off.
