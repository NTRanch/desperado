# AGENTS.md — Desperado (desperado-midnight tree)

## What this repo is

Desperado is a space-western arena-duel game for GitHub Game Off 2026:
one town, one night, one Form. Ten years ago the Adler family of
gunsmiths was murdered, and their youngest was framed for it. The
family secret — the Desperado, a magic-tech gun that changes shape
with its wielder's desire — was supposed to die with them. Tonight,
in the orbital desert town of San Aurelia, the heir comes back to
settle it: three duels between dusk and dawn against the Morrow
Combine, the arms conglomerate that profits from perpetual war and
killed to own the family's technique.

This tree (desperado-midnight) carries a `.godot/` directory and no
Nix flake; design material is `DESIGN.md` plus
`DESIGN-ADDENDUM-20261109.md`.

## The game (jam cut, from README.md)

- One place: San Aurelia — a single town block (plaza, family
  workshop, water-tower sightline) visited three times across one
  night: dusk, midnight, dawn. The same map changes state each pass.
- One mechanic: La Forma — the family's kata. A last-instant dodge
  or parry earns a Beat; Beats morph the Desperado mid-combo between
  three desires: Vengeance (dual pistols to Gatling pressure), Truth
  (rifle shots that expose weak points and hidden caches), Freedom
  (burst movement and route-opening).
- Depth through replay: six hidden Deseo caches, alternate duel
  openings, a no-kill boss route, four short endings, a speedrun
  timer, and a New Game+ "High Noon" remix.
- Shape: 25–35 minutes for a first clear. Stylised 2D/2.5D
  presentation, sunset-to-dawn palette passes.

## Status and licence

Pre-theme, per the README: the Game Off 2026 theme lands 2026-11-01
13:37 PST and becomes the plaza's rule; submissions close 2026-12-01
13:37 PST. Engine: Godot 4 (provisional until the theme lands).

This entry is an experiment as much as a contest entry: the build and
its media are iterated in the open, and the iteration record is part
of the deliverable. AI tools are used in development with human
direction; the jam's AI-use disclosure will be answered honestly at
submission.

Licence: see `LICENSE.md`. Source is public for the jam's
public-source requirement; all rights reserved.

## Layout

- `project.godot`, `export_presets.cfg`, `.godot/` — Godot 4 project.
- `scenes/`, `scripts/`, `assets/` — game content and code.
- `tests/`, `tools/` — tests and development tooling.
- `DESIGN.md`, `DESIGN-ADDENDUM-20261109.md` — design of record.
- `docs/lessons/` — lessons material.

## Build, test, run

- The project opens in Godot 4 (`project.godot`); exports are defined
  by `export_presets.cfg`.
- No flake.nix, Makefile, justfile, package.json, or Cargo manifest
  is present in this tree, so no scripted build/test entry points are
  claimed here — inspect `tests/` and `tools/` for the route a given
  change needs, and do not import commands from a sibling tree.

## Agent memory and skills

- Repo memory / roadmap material, where present, lives under
  `.agents/memory/`; lessons are under `docs/lessons/`.
- Skills slots: `.claude/skills/` for Claude Code skills. No repo
  `skills/` directory is present in this tree — do not invent one.
