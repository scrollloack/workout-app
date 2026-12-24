---
description: Runs a preset combo workout (Cindy, Chelsea, Angie) with its timer and saves the result
status: building
---
# Combo workouts

Built so far: everything under "What the user sees", in `index.html`. Waiting for the owner to try it on a phone.

## What the user sees
- The plan of the chosen combo: each movement with its reps, and how the combo is timed.
- The timer that fits the combo's kind:
  - as many rounds as possible: a countdown, and a "+1 round" button;
  - every minute on the minute: a countdown per minute, and the minute number;
  - for time: a stopwatch.
- The plan is scaled to the level chosen on the [dashboard](dashboard.md): minutes and reps only.
- A vibration at each new minute, with a switch to turn it off.
- Start, Pause and Finish buttons. Start, Pause and Resume are one button.
- A Cancel button while a combo is in progress, for a combo started by mistake. It asks once, then stops the combo and saves nothing.
- The screen stays on while a combo runs, so the phone can vibrate at each new minute. It may sleep again while the combo is paused or its time is up.
- One combo at a time: while one is in progress the level is locked, and other screens show a bar at the bottom with its name and clock that leads back to it.
- When the time of a countdown runs out the clock stops at 00:00 and waits for Finish.
- Tapping a movement opens it in the [exercise viewer](exercise-viewer.md).
- On Finish, the result (rounds or time) is saved with the date and shown in a short history, folded under "History" until tapped.

## Data it uses
- [workouts.js](../data/workouts.js) for the plans.
- Saved on the phone: `timer` (the combo in progress), `results` (finished workouts, newest first), `buzz` (the vibration switch).

## Done when
- [ ] Cindy, Chelsea and Angie each show the right plan and the right kind of timer.
- [ ] The timer keeps correct time when the screen is locked and reopened.
- [ ] A finished workout appears in the history after a reload.
- [ ] The phone vibrates at each new minute, and not when the switch is off.
- [ ] Cancel stops a combo and adds no line to the history.
- [ ] The screen stays on while a combo runs.

## Decided
- A Cancel button that stops a combo without saving it: yes (owner, 2026-12-24).
- Keep the screen on while a combo runs: yes (owner, 2026-12-24).
