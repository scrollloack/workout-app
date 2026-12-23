// Checks the data files and writes the verdict to data/check.md.
// Run from the workspace root: node data/check.mjs
import { writeFileSync } from 'node:fs';
import { EXERCISES } from './exercises.js';
import { LEVELS, PACES, WORKOUTS } from './workouts.js';

const problems = [];
for (const l of LEVELS) if (!l.name || !(l.scale > 0)) problems.push('level ' + l.id + ' needs a name and a scale above 0');
for (const p of PACES) if (!p.name || !(p.steps > 0)) problems.push('pace ' + p.id + ' needs a name and steps above 0');
if (PACES.filter(p => p.first).length !== 1) problems.push('exactly one pace must have first: true');
for (const list of [EXERCISES, WORKOUTS, LEVELS, PACES]) {
  const seen = new Set();
  for (const { id } of list) {
    if (!id || seen.has(id)) problems.push('missing or repeated id "' + id + '"');
    seen.add(id);
  }
}
for (const e of EXERCISES) {
  for (const field of ['name', 'main', 'help', 'tip']) if (!e[field]) problems.push(e.id + ' has no ' + field);
  if (!e.steps?.length) problems.push(e.id + ' has no steps');
  if (e.clip === undefined) problems.push(e.id + ' has no clip (use null until it is built)');
  if (e.clip && !(e.camera?.from?.length === 3 && e.camera?.at?.length === 3)) problems.push(e.id + ' has a clip but no camera { from, at }');
}
const ids = EXERCISES.map(e => e.id);
for (const w of WORKOUTS) {
  if (!['amrap', 'emom', 'for-time'].includes(w.kind)) problems.push(w.id + ' has unknown kind "' + w.kind + '"');
  if (w.kind !== 'for-time' && !(w.minutes > 0)) problems.push(w.id + ' needs minutes');
  if (!w.round?.length) problems.push(w.id + ' has no round');
  for (const [id, reps] of w.round ?? []) {
    if (!ids.includes(id)) problems.push(w.id + ' names unknown exercise "' + id + '"');
    if (!(reps > 0)) problems.push(w.id + ' has no reps for ' + id);
  }
}

const verdict = problems.length ? 'fail: ' + problems.join('; ') : 'pass';
writeFileSync(new URL('./check.md', import.meta.url), verdict + '\n');
console.log(verdict);
process.exitCode = problems.length ? 1 : 0;
