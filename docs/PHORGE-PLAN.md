# Desperado — evaluation and modular plan (D-1261)

**Status: DRAFT for the Owner's gate. Nothing here is built, and
nothing in this repository was changed except this file.** Written
2026-11-10. Gate numbers are proposals; a plan never declares a
keeper.

**Evidence basis.** Read at `7347ca0` (2026-11-09; 9 commits,
144 tracked files). **Read, not run**: no build, test or
playthrough was executed for this plan, so every state claim below
is the repository's own statement unless marked *seen* (a file was
opened and the fact is in it).

**The template referred to** is the studio template, `phorge`
repo, `docs/STUDIO-TEMPLATE.md` (stages T0–T9; a ❄ freeze point is
where a proposal becomes hashed data). The quality target is the
estate's bar library — all seven families — measured, when the
instrument exists, by the motion-study instrument (fathom plan
§6). No title is claimed to be at the bar by this document.

## What it is

A space-western arena-duel game for a public game jam (submission
window closes 2026-12-01 per the README). Godot 4, GDScript, frame
sprites. One town visited three times in one night; one mechanic
(a last-instant dodge or parry earns a Beat that morphs the weapon
between three forms).

## Where it stands

| Fact | Basis |
|---|---|
| Godot project with scenes, scripts, tests, tools, sprite and audio assets | seen |
| Two active checkouts on primo on other `pax/` branches (art stage 1; midnight), one with an uncommitted file — **not touched**; this plan is on a separate worktree from `origin/main` | git |
| Slate: GDScript · Godot 4 · frame sprites · run-and-gun; M / R2 / Art moderate (eye) / T1 *assumed* / D2 / P1 / Y1 | phorge slate |

## How the studio template applies

| Stage | Here |
|---|---|
| T0 | on the slate; Android export is marked *assumed* there |
| T4 → T5 | the sprite lane: drafts freeze to palette + sheet + tag timing. The art-stage branch is where this is happening |
| T7 | D2 class: core state exact, presentation judged. Phorge itself classes run-and-gun as a locked-timestep craft title — an exception, not a kit |
| T8 | art is eye-gated: the verdict pack is the schedule |
| T9 | jam deadline; storefront steps are the Owner's |

## Extraction lessons it consumes

Frame-animation timing (holds, on-ones / on-twos cadence, smear
frames) from the instrument's timing chart once it exists; SFW
technique only is needed here.

## Modules

- **D1 — Path record with the Android assumption resolved** (export
  proven or the cell stays *assumed*).
- **D2 — Sprite freeze manifest**: every shipped sheet with palette,
  tag table and hash.
- **D3 — Locked-timestep replay check** on the duel core.
- **D4 — Verdict pack for the art stage.**
- **D5 — Jam submission checklist** — Owner-gated remainder listed.

**Pick-up order.** D2 and D3 now; D4 when the art stage lands; D1; D5.
