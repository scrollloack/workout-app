# Loosen up - a parked workout

Status: **not in the app**. Nothing here is read by the app. It is a plan, written on 2026-12-28, to build later.

A 5-minute standing routine that loosens the whole body: five movements, one after another, 1 minute each. No floor work and no equipment. The idea of the five movements comes from a short reel the owner shared (https://www.facebook.com/share/r/1Faf4DQZja/). The names, steps and tips below are our own words.

| Order | Movement | Area | Time | The reel says |
|---|---|---|---|---|
| 1 | Soft hops | calves | 1 min | 60 seconds |
| 2 | Reach and swing | back of the legs, lower back | 1 min | 30 reps |
| 3 | Standing twist | waist | 1 min | 60 seconds |
| 4 | Diagonal swing | waist, shoulders | 1 min | 60 seconds |
| 5 | Loose arm cross | shoulders, chest | 1 min | no time shown |

Three things to know before building:

- The movements were read from still pictures of the reel, one per second, without the sound. Movement 5 is the least certain: check it against the reel.
- Movement 2 is 30 reps in the reel. At an easy pace that is about 1 minute, so it is planned as 1 minute like the others.
- The reel promises long life and better lymph flow. Those claims are not carried over: the tips below give only the reason the movement works the way it does.

## To build it, in this order

1. Paste the five entries of step 1 into `exercises.js`, before the closing `];`.
2. Paste the workout of step 2 into `workouts.js`.
3. Teach the check and the timer the kind `circuit`, if [posture-reset.md](posture-reset.md) has not done it yet: its steps 2 (the comment lines), 3 and 4. Both workouts use the same kind, so this is done once.
4. Add the line of step 3 to `../features/combo-workouts.md`.
5. Run `node data/check.mjs`. It must say `pass`.
6. Build the five animations by `../tools/CONTEXT.md`. They need three muscle zones the model does not have yet: `calves`, `obliques` and `upperback` (the last one is shared with Posture reset). No extra objects.

None of this has been built or tested.

## 1. The exercises, for `exercises.js`

```js
  {
    id: 'soft-hop', name: 'Soft hops', clip: null,
    main: { calves: 'Calves' },
    help: { quads: 'Quads' },
    steps: ['Stand tall, arms loose, knees soft.',
      'Bounce on the balls of the feet. The toes barely leave the floor.',
      'Land quietly and go straight into the next bounce.'],
    tip: 'The calf and its tendon work like a spring: they store the landing and give it back. Small, quiet bounces load that spring without jarring the knees.',
  },
  {
    id: 'reach-swing', name: 'Reach and swing', clip: null,
    main: { hams: 'Hamstrings', lowback: 'Lower back' },
    help: { glutes: 'Glutes', shoulders: 'Shoulders' },
    steps: ['Stand with feet hip-width apart and reach both arms overhead.',
      'Let the arms swing down and back past the hips while you fold forward with soft knees.',
      'Swing the arms forward and up to stand tall again.'],
    tip: 'Fold at the hips and keep the knees soft. Then the hamstrings and glutes lower and lift the trunk, and the lower back only has to stay steady.',
  },
  {
    id: 'standing-twist', name: 'Standing twist', clip: null,
    main: { obliques: 'Side abs' },
    help: { lowback: 'Lower back', glutes: 'Glutes' },
    steps: ['Stand with feet shoulder-width apart, knees soft, arms hanging loose.',
      'Turn the chest to one side and let the arms wrap around the body.',
      'Turn to the other side, in one easy rhythm.'],
    tip: 'The lower back turns only a little; most of a twist comes from the hips and the upper back. Let the hips turn with the chest, so the lower back is not forced.',
  },
  {
    id: 'diagonal-swing', name: 'Diagonal swing', clip: null,
    main: { obliques: 'Side abs', shoulders: 'Shoulders' },
    help: { glutes: 'Glutes', quads: 'Quads' },
    steps: ['Stand with feet wider than the shoulders, hands together low beside one hip.',
      'Swing both arms up and across to above the other shoulder, turning the hips and lifting the back heel.',
      'Swing back down the same path. Change sides halfway.'],
    tip: 'The push starts at the floor: the legs turn the hips, the hips turn the trunk, and the arms come last. Lifting the back heel lets the hip turn, so the knee is not twisted.',
  },
  {
    id: 'arm-cross', name: 'Loose arm cross', clip: null,
    main: { shoulders: 'Shoulders', chest: 'Chest' },
    help: { upperback: 'Upper back' },
    steps: ['Stand tall with the arms hanging heavy.',
      'Swing both arms out to the sides, then let them cross in front of the chest.',
      'Change which arm is on top each time. Keep the hands and elbows loose.'],
    tip: 'A relaxed arm swings like a pendulum, so the shoulder moves through its range with very little muscle effort. That makes it a gentle way to finish.',
  },
```

## 2. The workout, for `workouts.js`

```js
  { id: 'loosen-up', name: 'Loosen up', kind: 'circuit', minutes: 5,
    round: [['soft-hop', 1], ['reach-swing', 1], ['standing-twist', 1], ['diagonal-swing', 1], ['arm-cross', 1]] },
```

## 3. The spec, for `../features/combo-workouts.md`

Under "Done when":

```md
- [ ] Loosen up shows five movements of 1 minute each, counts each one down, names the movement in progress and stops at 5 minutes.
```

## Open questions, for the owner

- How long is movement 5? The reel shows no time for it. Planned as: 1 minute. Recommended: keep it, so every movement changes on the minute and the phone's vibration marks each change.
- Should the level change Loosen up? Planned as: no, 5 minutes at every level, the same answer as for Posture reset. Recommended: keep it.
