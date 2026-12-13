# AGENTS.md — Desperado (desperado-canon-wt worktree)

## What this repo is

Desperado is a space-western arena-duel game for GitHub Game Off 2026:
one town, one night, one Form. Ten years ago the Adler family of
gunsmiths was murdered and their youngest framed for it; tonight, in
the orbital desert town of San Aurelia, the heir returns to settle it
in three duels between dusk and dawn against the Morrow Combine. The
family secret is the Desperado, a magic-tech gun that changes shape
with its wielder's desire.

This worktree is the canon-carrying tree: it adds `docs/CAST-CANON.md`
and `docs/EDITION-DESIGN.md` and a `TODO.md` alongside the design
documents, and it carries the Nix flake the sibling tree lacks.

## The game (jam cut, from README.md)

- One place: San Aurelia — a single town block (plaza, family
  workshop, water-tower sightline) visited three times across one
  night: dusk, midnight, dawn. The same map changes state each pass.
- One mechanic: La Forma — a last-instant dodge or parry earns a
  Beat; Beats morph the Desperado mid-combo between three desires:
  Vengeance (dual pistols to Gatling pressure), Truth (rifle shots
  that expose weak points and hidden caches), Freedom (burst
  movement and route-opening).
- Depth through replay: six hidden Deseo caches, alternate duel
  openings, a no-kill boss route, four short endings, a speedrun
  timer, and a New Game+ "High Noon" remix.
- Shape: 25–35 minutes for a first clear; stylised 2D/2.5D
  presentation, sunset-to-dawn palette passes.

Status in the README: pre-theme. The Game Off 2026 theme lands
2026-11-01 13:37 PST and becomes the plaza's rule; submissions close
2026-12-01 13:37 PST. Engine: Godot 4 (provisional until the theme
lands). The build and its media are iterated in the open, and the
iteration record is part of the deliverable.

## Layout

- `project.godot`, `export_presets.cfg` — Godot 4 project and exports.
- `scenes/`, `scripts/`, `assets/` — game content and code.
- `tests/`, `tools/` — tests and development tooling.
- `DESIGN.md`, `DESIGN-ADDENDUM-20261109.md`, `TODO.md` — design of
  record and open work.
- `docs/` — `CAST-CANON.md`, `EDITION-DESIGN.md`, hero plates image,
  and `lessons/`.
- `flake.nix` / `flake.lock` — Nix dev environment (see below).

## Build, test, run

- `nix develop` — dev shell with the pinned toolchain for this repo's
  stack (the flake pins the Godot editor/engine binary the project
  opens with; form is devShell only).
- `nix flake check` — evaluates the shell; the flake header calls it
  the hermetic gate this stack supports today.
- Godot projects export outside the sandbox, per `flake.nix`.
- Estate pin: nixpkgs is pinned to the same revision across the
  estate (proven by phlow's flake.lock, 2026-12-02).
- No Makefile, justfile, package.json, or Cargo manifest is present
  in this tree, so no other build/test entry points are claimed here;
  check `tests/` and `tools/` for what a given change needs.

## Conventions the evidence states

- Canon lives in `docs/CAST-CANON.md` and the DESIGN documents — treat
  them as the design of record for cast and edition decisions.
- AI tools are used in development with human direction (README
  status section); the iteration record is part of the deliverable,
  so keep it honest and current.

## Agent memory and skills

- Repo memory / roadmap material, where present, lives under
  `.agents/memory/`; lessons material is under `docs/lessons/`.
- Skills slots: `.claude/skills/` for Claude Code skills. No repo
  `skills/` directory is present in this tree — do not invent one.
