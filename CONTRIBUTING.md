# Contributing

Thank you for wanting to help. This page says how to propose a change and what a change must pass before it is merged.

## Before you start

- For a bug, a wrong exercise cue or a small fix: open a pull request straight away.
- For a new exercise, a new part of the app or anything that changes how the app looks: open an issue first and describe it. That saves you from building something that will not be merged.

To run the app on your computer, follow "Run it on a computer" in the [README](README.md).

## The rules of this project

1. **No build step and no new dependencies.** The app is plain HTML, CSS and JavaScript that a browser runs as it is. `vendor/` holds the only libraries, copied in as files: three.js, Lucide icons, Radix Colors and Open Props. Do not edit them, and ask before adding another.
2. **No server and no tracking.** Whatever a user logs is saved on their own phone and is sent nowhere.
3. **One home per fact.** Exercise and workout facts live in `data/` only. Do not type an exercise name, a rep count or a muscle name into the page or into a spec.
4. **Generated files are never edited by hand**: `assets/human.glb`, `features/_index.md` and `data/check.md`. Change what builds them and build again.
5. **Plain words.** The owner is new to programming. Write code comments, specs and pull request text so a beginner can follow them. Short and clear is better than clever.
6. **Small changes.** One pull request does one thing. Do not add options or features that nobody asked for.

## Where to make your change

[AGENTS.md](AGENTS.md) has the full table. In short:

| You want to | Start here |
|---|---|
| add or fix an exercise or a combo workout | [data/CONTEXT.md](data/CONTEXT.md) |
| add or fix an animation or a muscle zone | [tools/CONTEXT.md](tools/CONTEXT.md) |
| change a part of the app | its spec in `features/`, through [features/CONTEXT.md](features/CONTEXT.md) |
| add a new part to the app | copy [_templates/feature.md](_templates/feature.md) into `features/` and fill it in |

A part of the app is built to the "Done when" list in its spec, and nothing more. If you think it needs more, add a line under "Open questions" in the spec and say what you recommend.

## Checks to run before you open a pull request

```
node data/check.mjs
python -I _tools/links.py
python -I _tools/index.py features
python -I _tools/offline.py
```

- The first must write `pass` to `data/check.md`.
- The second must report `0 broken`.
- The third rebuilds `features/_index.md`; commit the result if it changed.
- The fourth must print `pass`. If it names a file, add it to or remove it from the list in `sw.js`.

Then open the app and try your change by hand, at a phone width of 360 px (in the browser's developer tools) and with the keyboard only. Look at the browser console: it must show no errors.

If you changed `tools/build_model.py`, run a full build as described in [tools/CONTEXT.md](tools/CONTEXT.md), look at the pictures in `tools/check/`, and commit the new `assets/human.glb` together with the script.

## Exercise content

Steps and tips must be correct and safe for a beginner. For a new or changed cue, name your source in the pull request (a coaching manual, a physiotherapy text, a published study). Keep each exercise to three steps and one tip.

## Pull requests

- Branch from `main` and keep the branch up to date with it.
- Write the commit message as one short line that says what the change does, for example `Add lunge animation`. Add a few lines below it if the reason is not obvious.
- In the pull request, say what you changed, how you tried it, and add a screenshot if anything visible changed.

## Reporting a bug

Open an issue with:

- what you did, what you expected and what happened instead;
- the phone or computer, and the browser with its version;
- a screenshot, and any red error text from the browser console if you can get it.

## Licence

By contributing you agree that your work is released under the project's [MIT licence](LICENSE).
