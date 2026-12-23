// The exercises the app offers. The dashboard lists them in this order.
//   id     short name used by workouts.js and by saved history; never change one that is in use
//   clip   name of the animation inside assets/human.glb, or null until tools/build_model.py has built it
//   main   muscle zones shown in red: { zone name in the model: label for the user }
//   help   muscle zones shown in light red, same shape
//   steps  how to do one rep, in order
//   tip    one short biomechanics reason
export const EXERCISES = [
  {
    id: 'air-squat', name: 'Air squat', clip: 'squat',
    main: { quads: 'Quads', glutes: 'Glutes' },
    help: { hams: 'Hamstrings', lowback: 'Lower back' },
    steps: ['Stand with feet shoulder-width apart, toes slightly out.',
      'Send the hips back and down until they are below the knees.',
      'Push through the whole foot to stand tall.'],
    tip: 'Keep your weight over the middle of the foot. Balanced there, hips and knees share the load. Knees may pass the toes as long as the heels stay down.',
  },
  {
    id: 'push-up', name: 'Push-up', clip: null,
    main: { chest: 'Chest', triceps: 'Triceps' },
    help: { shoulders: 'Shoulders', abs: 'Abs' },
    steps: ['Hands under the shoulders, body straight from head to heels.',
      'Lower until the chest is just above the floor, elbows about 45° from the body.',
      'Push the floor away until the arms are straight.'],
    tip: 'A straight body works as one stiff lever. If the hips sag, the lower back takes load that the chest and arms should carry.',
  },
  {
    id: 'pull-up', name: 'Pull-up', clip: null,
    main: { lats: 'Lats', biceps: 'Biceps' },
    help: { forearms: 'Forearms', shoulders: 'Shoulders' },
    steps: ['Hang with arms straight, hands just outside the shoulders.',
      'Pull the shoulder blades down, then pull until the chin clears the bar.',
      'Lower under control to a full hang.'],
    tip: 'Think "elbows to ribs", not "chin to bar". Driving the elbows down puts the big back muscles in charge, so the smaller arm muscles tire later.',
  },
  {
    id: 'sit-up', name: 'Sit-up', clip: null,
    main: { abs: 'Abs' },
    help: { hipflex: 'Hip flexors' },
    steps: ['Lie on your back, knees bent, feet flat.',
      'Curl up, ribs toward hips, until the chest reaches the thighs.',
      'Lower slowly, one part of the back at a time.'],
    tip: 'The abs bend the spine and the hip flexors lift the torso. Curl first, then lift, and keep the hands light so the neck is not pulled.',
  },
];
