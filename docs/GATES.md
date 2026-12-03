# Desperado — gates

Version of record: **0.2.0** (development register; `config/version` in
`project.godot`). The previous stamp was the git tag `v0.1.0-dusk-slice`
only — the project file carried no version before 2026-12-02.

Two headless gates exist in-tree. Both run from the project root with
Godot 4.7 and print per-check PASS/FAIL lines, a result line, and quit
0 (pass) / 1 (fail). There is no other test suite in this repo.

## Smoke — scroller slice

```
godot --headless --path . --script res://tools/smoke.gd
```

Script: `tools/smoke.gd`. Drives the real scroller level with
`Input.action_press`: run, Vengeance fire, roll-through Beat, Shift
inside the chain window, Truth and Freedom shots, then the boss duel
through the real damage path. Pass evidence: `SMOKE RESULT: 30 checks,
0 failures` (count as of 2026-12-02) and exit code 0.

## Selftest — scripted full loop

```
godot --headless --audio-driver Dummy res://tests/selftest.tscn
```

Script: `tests/selftest.gd`. Drives the real game end to end: title →
intro dialogue → exploration → testimony → duels 1–3 → workshop
flashbacks → boss → stance choice → ending. Pass evidence:
`SELFTEST RESULT: <n> checks, 0 failures` and exit code 0. The only
test concession is `Player.test_damage_mult`, which scales damage so
duels resolve in bounded time; every state transition is the game's own.
