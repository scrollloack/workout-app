---
description: Times a walk and estimates the steps from the minutes walked
status: building
---
# Walk timer

A web app cannot count real steps while the phone is locked, so this estimates them.

Built so far: everything under "What the user sees", in `index.html`, opened from "Walk" on the [dashboard](dashboard.md). Waiting for the owner to try it on a phone.

## What the user sees
- Start, Pause and Stop buttons, and the time walked. Start, Pause and Resume are one button.
- A Cancel button while a walk is in progress, for a walk started by mistake. It asks once, then stops the walk and saves nothing.
- Estimated steps = minutes walked x the steps per minute of the chosen pace, labelled "estimated".
- A "Pace" dropdown in plain words (Stroll, Walk, Brisk walk, Jog, Run), on Walk for a new user. Nobody has to know their steps per minute.
- Changing the pace in the middle of a walk changes only the steps still to come.
- On Stop, the walk is saved with the date, the time and the estimate of that moment, and shown in a short history (the last 10 walks), folded under "History" until tapped.
- A walk and a combo workout can run at the same time; each keeps its own clock.

## Data it uses
- The paces and their steps per minute are in [workouts.js](../data/workouts.js).
- Saved on the phone: `pace` (the chosen pace), `walk` (the walk in progress) and `walks` (the past walks, newest first).

## Done when
- [ ] The time is still correct after the screen was locked and reopened.
- [ ] Changing the pace changes the estimate from that moment on.
- [ ] A stopped walk appears in the history after a reload.
- [ ] Cancel stops a walk and adds no line to the history.

## Decided
- A Cancel button that stops a walk without saving it: yes, together with the same button for combo workouts (owner, 2026-12-24).
