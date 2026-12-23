---
description: Times a walk and estimates the steps from the minutes walked
status: building
---
# Walk timer

A web app cannot count real steps while the phone is locked, so this estimates them.

Built so far: everything under "What the user sees", in `index.html`, opened by the "Walk timer" button on the [dashboard](dashboard.md). Waiting for the owner to try it on a phone.

## What the user sees
- Start, Pause and Stop buttons, and the time walked. Start, Pause and Resume are one button.
- Estimated steps = minutes walked x steps per minute, labelled "estimated".
- A steps-per-minute setting, 100 by default, that the user can change, from 40 to 200.
- On Stop, the walk is saved with the date, the time and the estimate of that moment, and shown in a short history (the last 10 walks).
- A walk and a combo workout can run at the same time; each keeps its own clock.

## Data it uses
- Saved on the phone: `pace` (the steps-per-minute setting), `walk` (the walk in progress) and `walks` (the past walks, newest first).

## Done when
- [ ] The time is still correct after the screen was locked and reopened.
- [ ] Changing steps per minute changes the estimate.
- [ ] A stopped walk appears in the history after a reload.

## Open questions
- Should there be a Cancel button that stops a walk without saving it? Today a walk started by mistake can only be ended with Stop, which adds a line to the history. Recommended: yes, together with the same button for combo workouts.
