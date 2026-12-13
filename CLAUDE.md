# CLAUDE.md — Desperado (desperado-canon-wt)

Read `AGENTS.md` first: it is the primary instruction file for this
repo. Do not assume another instruction file was auto-loaded. If
anything here conflicts with `AGENTS.md`, surface the conflict instead
of silently weakening the repo rules in `AGENTS.md`.

## Claude Code notes

- This is the canon worktree of Desperado: `docs/CAST-CANON.md` and
  `docs/EDITION-DESIGN.md` here are the design of record. Do not
  import canon decisions from a sibling desperado tree without
  checking these files.
- Skills discovery: `.claude/skills/` for repo-local Claude Code
  skills. This tree has no `skills/` directory.
- Memory: project memory, where present, lives under
  `.agents/memory/`; lessons are under `docs/lessons/`.
- Preferred verification route, per `flake.nix`: `nix flake check`
  evaluates the dev shell — the hermetic gate this stack supports
  today. Godot exports happen outside the Nix sandbox.
