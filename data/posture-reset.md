# Posture reset - a parked workout

Status: **not in the app**. Nothing here is read by the app. It is a plan, written on 2026-12-28, to build later.

A 4-minute routine for the neck, shoulders, chest and back: four movements, one after another, 1 minute each. The idea of the four movements comes from a short reel the owner shared (https://www.facebook.com/share/r/1Eap9UG5nr/). The steps and tips below are our own words.

| Order | Movement | Area | Time |
|---|---|---|---|
| 1 | Chin tuck | neck | 1 min |
| 2 | Wall angel | shoulders | 1 min |
| 3 | Doorway chest stretch | chest | 1 min |
| 4 | Lying Y raise | back | 1 min |

## To build it, in this order

1. Paste the four entries of step 1 into `exercises.js`, before the closing `];`.
2. Paste the workout of step 2 into `workouts.js`.
3. Teach the check and the timer the new kind, `circuit` (steps 3 and 4).
4. Add the lines of step 5 to `../features/combo-workouts.md`.
5. Run `node data/check.mjs`. It must say `pass`.
6. Build the four animations by `../tools/CONTEXT.md`. They need two muscle zones the model does not have yet, `neck` and `upperback`, and two objects, a wall and a door frame.

All of steps 1 to 5 was built and tested once on 2026-12-28 (data check `pass`, timer maths right in 13 of 13 cases), then taken out again at the owner's request. It was never tried in a browser or on a phone.

## 1. The exercises, for `exercises.js`

```js
  {
    id: 'chin-tuck', name: 'Chin tuck', clip: null,
    main: { neck: 'Deep neck muscles' },
    help: { upperback: 'Upper back' },
    steps: ['Stand or sit tall, eyes level.',
      'Slide the head straight back, as if making a double chin. Do not tilt it up or down.',
      'Hold for two seconds, then let it come forward again.'],
    tip: 'The head is heavy. The further it sits in front of the shoulders, the harder the back of the neck works to hold it. Sliding it back trains the small front muscles that keep it stacked over the spine.',
  },
  {
    id: 'wall-angel', name: 'Wall angel', clip: null,
    main: { upperback: 'Upper back', shoulders: 'Shoulders' },
    help: { abs: 'Abs' },
    steps: ['Stand with heels, hips, upper back and head against a wall.',
      'Raise the arms into a goalpost shape, elbows and backs of the hands on the wall.',
      'Slide the hands up as far as they stay on the wall, then back down.'],
    tip: 'The wall stops the lower back from arching to fake the reach, so the shoulder blades must do the turning. Go only as high as the hands stay on the wall.',
  },
  {
    id: 'doorway-stretch', name: 'Doorway chest stretch', clip: null,
    main: { chest: 'Chest' },
    help: { shoulders: 'Shoulders' },
    steps: ['Stand in a doorway, forearms on the frame, elbows at shoulder height.',
      'Step one foot through and let the chest move forward until it stretches.',
      'Breathe slowly and hold. Ease off if the shoulder pinches.'],
    tip: 'A short, tight chest pulls the shoulders forward. Lengthening it lets the upper back hold the shoulders back without a fight.',
  },
  {
    id: 'y-raise', name: 'Lying Y raise', clip: null,
    main: { upperback: 'Upper back', lowback: 'Lower back' },
    help: { glutes: 'Glutes', shoulders: 'Shoulders' },
    steps: ['Lie face down, arms overhead in a Y, thumbs up, eyes on the floor.',
      'Lift the arms and chest a few centimetres by pulling the shoulder blades back and down.',
      'Hold for two seconds, then lower slowly.'],
    tip: 'Sitting leaves the back muscles long and slack. Lifting against gravity makes them shorten under load, which is what holds the chest up when you stand. Looking at the floor keeps the neck in line.',
  },
```

## 2. The workout, for `workouts.js`

Add to the comment at the top of the file:

```js
//            'circuit'  one movement after another, each for its own time; `minutes` is the total
//            in a circuit the number is that movement's minutes, not reps
// A circuit is the same at every level.
```

Add to `WORKOUTS`:

```js
  { id: 'posture', name: 'Posture reset', kind: 'circuit', minutes: 4,
    round: [['chin-tuck', 1], ['wall-angel', 1], ['doorway-stretch', 1], ['y-raise', 1]] },
```

## 3. The check, for `check.mjs`

```diff
-  if (!['amrap', 'emom', 'for-time'].includes(w.kind)) problems.push(w.id + ' has unknown kind "' + w.kind + '"');
+  if (!['amrap', 'emom', 'for-time', 'circuit'].includes(w.kind)) problems.push(w.id + ' has unknown kind "' + w.kind + '"');
+  if (w.kind === 'circuit' && w.minutes !== w.round?.reduce((sum, [, m]) => sum + m, 0)) problems.push(w.id + ' is a circuit: the minutes of its movements must add up to its minutes');
```

## 4. The timer, for `../index.html`

The timer counts each movement down and shows its name and place, for example "Wall angel · 2 of 4". The phone already vibrates at each new minute, which is each new movement. The lines may have moved since 2026-12-28: find them by their text.

```diff
   'for-time': () => 'One round, as fast as you can:',
+  circuit: minutes => `One movement after another, ${minutes} minutes in all:`,
 };
-// A combo at one level: only its minutes and reps change.
+// A combo at one level: only its minutes and reps change. A circuit is the same at every level.
 function plan(w, levelId = level) {
   const l = LEVELS.find(x => x.id === levelId) ?? LEVELS[0];
-  const scale = n => Math.max(1, Math.round(n * l.scale));
+  const scale = n => w.kind === 'circuit' ? n : Math.max(1, Math.round(n * l.scale));
```

```diff
-      `<button type="button" data-exercise="${id}">${reps} × ${EXERCISES.find(e => e.id === id).name}</button>`).join('')}</div>
+      `<button type="button" data-exercise="${id}">${reps}${w.kind === 'circuit' ? ' min' : ''} × ${EXERCISES.find(e => e.id === id).name}</button>`).join('')}</div>
```

```diff
-// What the timer shows after `seconds` of work: a countdown for amrap, a countdown per minute for emom, a stopwatch for for-time.
-function reading(kind, minutes, seconds, rounds) {
+// What the timer shows after `seconds` of work: a countdown for amrap, a countdown per minute for emom, a stopwatch for for-time,
+// a countdown per movement for a circuit (`round` is its list of movements).
+function reading(kind, minutes, seconds, rounds, round) {
   const total = minutes * 60, over = kind !== 'for-time' && seconds >= total, s = Math.floor(over ? total : seconds);
+  let i = 0, end = 0; // circuit: the movement in progress, and the second it ends at
+  if (kind === 'circuit' && !over) while ((end += round[i][1] * 60) <= s) i++;
   return {
     over,
-    clock: clockText(kind === 'for-time' ? s : over ? 0 : kind === 'emom' ? 60 - s % 60 : total - s),
+    clock: clockText(kind === 'for-time' ? s : over ? 0 : kind === 'emom' ? 60 - s % 60 : kind === 'circuit' ? end - s : total - s),
     label: kind === 'for-time' ? 'Tap Finish at your last rep.'
       : kind === 'amrap' ? (over ? 'Time is up. Add your last round, then tap Finish. ' : '') + 'Rounds: ' + rounds
-      : over ? 'Time is up. Tap Finish to save.' : 'Minute ' + (Math.floor(s / 60) + 1) + ' of ' + minutes,
+      : over ? 'Time is up. Tap Finish to save.'
+      : kind === 'circuit' ? EXERCISES.find(e => e.id === round[i][0]).name + ' · ' + (i + 1) + ' of ' + round.length
+      : 'Minute ' + (Math.floor(s / 60) + 1) + ' of ' + minutes,
   };
 }
 // Self-check of the clock maths. A failure shows as an error in the browser console.
 for (const [args, clock] of [[['amrap', 10, 65.4, 0], '08:55'], [['emom', 15, 125, 0], '00:55'],
-  [['for-time', undefined, 754, 0], '12:34'], [['amrap', 10, 9999, 0], '00:00']])
+  [['for-time', undefined, 754, 0], '12:34'], [['amrap', 10, 9999, 0], '00:00'],
+  [['circuit', 3, 125, 0, [['push-up', 2], ['air-squat', 1]]], '00:55'], [['circuit', 3, 119, 0, [['push-up', 2], ['air-squat', 1]]], '00:01']])
   console.assert(reading(...args).clock === clock, 'reading', args, 'should show', clock);

-const timerReading = w => reading(w.kind, plan(w, timer?.level).minutes, timer ? elapsed(timer) : 0, timer ? timer.rounds : 0);
+const timerReading = w => reading(w.kind, plan(w, timer?.level).minutes, timer ? elapsed(timer) : 0, timer ? timer.rounds : 0, w.round);
```

## 5. The spec, for `../features/combo-workouts.md`

Under "What the user sees", in the list of timers:

```md
  - circuit (Posture reset): a countdown per movement, with the movement's name and its place in the list.
```

At the end of the line about levels: `A circuit is the same at every level.`

Under "Done when":

```md
- [ ] Posture reset shows four movements of 1 minute each, counts each one down, names the movement in progress and stops at 4 minutes.
```

## Open question, for the owner

- Should the level change Posture reset? Planned as: no, 4 minutes at every level, because the request was for a 4-minute routine. Recommended: keep it. The other choice is 30, 45 and 60 seconds per movement for Beginner, Mid and Advanced.
