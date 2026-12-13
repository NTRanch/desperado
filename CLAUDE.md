# CLAUDE.md — Desperado (desperado-midnight)

Read `AGENTS.md` first: it is the primary instruction file for this
repo. Do not assume another instruction file was auto-loaded. If
anything here conflicts with `AGENTS.md`, surface the conflict instead
of silently weakening the repo rules in `AGENTS.md`.

## Claude Code notes

- This tree has no Nix flake and no scripted build entry points in
  its evidence: work through the Godot 4 project (`project.godot`,
  `export_presets.cfg`) and inspect `tests/` / `tools/` directly.
  Do not borrow a sibling desperado tree's flake or commands.
- Skills discovery: `.claude/skills/` for repo-local Claude Code
  skills. This tree has no `skills/` directory.
- Memory: project memory, where present, lives under
  `.agents/memory/`; lessons are under `docs/lessons/`.
- Design of record here is `DESIGN.md` with
  `DESIGN-ADDENDUM-20261109.md`; check both before changing game
  behaviour.
