// The service worker: a small program the browser keeps next to the app.
// It saves the app's files on the phone, so the app opens with no internet.

// Every file the app needs. `python -I _tools/offline.py` checks this list against the folders.
const FILES = [
  './',
  'manifest.json',
  'assets/human.glb',
  'data/exercises.js',
  'data/workouts.js',
  'icons/icon-192.png',
  'icons/icon-512.png',
  'icons/icon.svg',
  'vendor/lucide/icons/arrow-left.svg',
  'vendor/lucide/icons/chevron-down.svg',
  'vendor/lucide/icons/dumbbell.svg',
  'vendor/lucide/icons/footprints.svg',
  'vendor/lucide/icons/minus.svg',
  'vendor/lucide/icons/moon.svg',
  'vendor/lucide/icons/palette.svg',
  'vendor/lucide/icons/pause.svg',
  'vendor/lucide/icons/play.svg',
  'vendor/lucide/icons/plus.svg',
  'vendor/lucide/icons/sun.svg',
  'vendor/lucide/icons/timer.svg',
  'vendor/open-props/borders.min.css',
  'vendor/open-props/fonts.min.css',
  'vendor/open-props/shadows.min.css',
  'vendor/open-props/sizes.min.css',
  'vendor/radix-colors/gray-dark.css',
  'vendor/radix-colors/gray.css',
  'vendor/radix-colors/indigo-dark.css',
  'vendor/radix-colors/indigo.css',
  'vendor/radix-colors/lime-dark.css',
  'vendor/radix-colors/lime.css',
  'vendor/radix-colors/orange.css',
  'vendor/radix-colors/red-dark.css',
  'vendor/radix-colors/red.css',
  'vendor/radix-colors/slate-dark.css',
  'vendor/radix-colors/slate.css',
  'vendor/radix-colors/teal.css',
  'vendor/radix-colors/violet.css',
  'vendor/three/build/three.core.js',
  'vendor/three/build/three.module.js',
  'vendor/three/examples/jsm/controls/OrbitControls.js',
  'vendor/three/examples/jsm/loaders/GLTFLoader.js',
  'vendor/three/examples/jsm/utils/BufferGeometryUtils.js',
  'vendor/three/examples/jsm/utils/SkeletonUtils.js',
];
const SAVED = 'workout';

// First visit: save every file, then start working at once.
self.addEventListener('install', e => e.waitUntil(caches.open(SAVED).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

// Every request: ask the internet first and save the fresh answer, so a new version arrives on the next visit.
// With no internet, hand back the saved copy.
// shortcut: on a very slow connection the app waits for the internet before it uses the saved copy; switch to saved-copy-first if that hurts.
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(fetch(e.request).then(fresh => {
    if (fresh.ok) { const copy = fresh.clone(); e.waitUntil(caches.open(SAVED).then(c => c.put(e.request, copy))); }
    return fresh;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }))); // ignoreSearch: "?show=walk" still finds the saved page
});
