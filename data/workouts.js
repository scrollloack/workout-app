// The combo workouts the app offers. The dashboard lists them in this order.
//   id       short name used by saved history; never change one that is in use
//   kind     'amrap'    as many rounds as possible in `minutes`
//            'emom'     one round at the start of every minute, for `minutes`
//            'for-time' do the round once, as fast as possible (no `minutes`)
//   round    the movements of one round, in order: [exercise id from exercises.js, reps]
// Advanced is the workout as written here; the other levels scale it.
export const WORKOUTS = [
  { id: 'cindy', name: 'Cindy', kind: 'amrap', minutes: 20,
    round: [['pull-up', 5], ['push-up', 10], ['air-squat', 15]] },
  { id: 'chelsea', name: 'Chelsea', kind: 'emom', minutes: 30,
    round: [['pull-up', 5], ['push-up', 10], ['air-squat', 15]] },
  { id: 'angie', name: 'Angie', kind: 'for-time',
    round: [['pull-up', 100], ['push-up', 100], ['sit-up', 100], ['air-squat', 100]] },
];

// Levels, easiest first. A combo's minutes and reps are multiplied by `scale`, then rounded.
export const LEVELS = [
  { id: 'beginner', name: 'Beginner', scale: 0.5 },
  { id: 'mid', name: 'Mid', scale: 0.75 },
  { id: 'advanced', name: 'Advanced', scale: 1 },
];

// Paces the walk timer offers, slowest first. `steps` is a typical number of steps per minute for an adult.
// `first: true` marks the one a new user starts on; exactly one pace has it.
export const PACES = [
  { id: 'stroll', name: 'Stroll', steps: 80 },
  { id: 'walk', name: 'Walk', steps: 100, first: true },
  { id: 'brisk', name: 'Brisk walk', steps: 120 },
  { id: 'jog', name: 'Jog', steps: 150 },
  { id: 'run', name: 'Run', steps: 170 },
];
