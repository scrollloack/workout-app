---
description: Times a walk and estimates the steps from the minutes walked
status: planned
---
# Walk timer

A web app cannot count real steps while the phone is locked, so this estimates them.

## What the user sees
- Start, Pause and Stop buttons, and the time walked.
- Estimated steps = minutes walked x steps per minute, labelled "estimated".
- A steps-per-minute setting, 100 by default, that the user can change.
- On Stop, the walk is saved with the date and shown in a short history.

## Data it uses
- Saved on the phone: the steps-per-minute setting and the past walks.

## Done when
- [ ] The time is still correct after the screen was locked and reopened.
- [ ] Changing steps per minute changes the estimate.
- [ ] A stopped walk appears in the history after a reload.
