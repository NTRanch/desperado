# Desperado — Art Style Bible (Stage 1: style lock)

Status: Stage 1 lock, 2026-11-09. Authority order: the ruled
plates and the heir bust (repo assets) outrank this document;
this document outranks any single generated frame. Verdicts on
art are the Owner's eye; nothing here is "approved" until the
Owner rules on the Stage-1 verdict pack.

## 1. The look in one paragraph

Hand-dense pixel art in the Metal Slug grammar — chunky
silhouettes readable at speed, few colours per part, hard
1 px outlines, constant small motion — wearing a sci-fi
western: rust-brown long coats and gold trim over cream wrap
tunics, energy-bolt guns whose tips carry the La Forma colour,
adobe-and-timber San Aurelia under a sky that shifts per pass.
If a frame cannot be read as a silhouette at game scale, it
fails, whatever its detail.

## 2. Colour authority — the passes

Derived by sampling the ruled plates
(`assets/plates/town_*.png`, D-865 records). Production rule:
sprites are drawn in their character palette (§3); the pass
grade is applied by the scene (the slice already modulates
per pass via `Content.PASS_MODULATE`), never baked into
sprites.

| Pass | Sky top | Sky mid | Horizon | Ground | Accent |
|---|---|---|---|---|---|
| Dusk | #A97D97 | #8D5249 | #DD9B74 | #F6D78B | lantern #ECC065 |
| Midnight | #3D416B | #31293B | #4F515C | #5B716E | window #576455 |
| Dawn | #AD819C | #91554B | #E39F76 | #FBDB8D | lantern #F1C467 |

Dusk plate body colours (the town's material palette):
plaster #D6A574 / #BE8C76, timber #44332E, roof #986A50,
shadow #694D42.

## 3. The hero palette (29 colours, fixed)

`assets/sprites/hero/hero_palette.gpl` is the machine form.
Groups: outline #191008; hair #14100F / #3A2C28 with the
cream rim streak #E9DCC3 (the bust's signature — one pixel
wide, back edge only); skin #E0A173 / #C47F4E / #F2C096,
eye amber #B85C1E; coat rust #69372A / #8A5138 / #42231A,
lining #2E1A12; tunic cream #E8DCC4 / #C9B28E; gold #D99E40 /
#F2C063; pants #26202B / #3A3442; boots #5E3A26 / #3A2415;
gunmetal #26242C / #4A4654; flash #FFE9A8 / #FFFFF0 /
#FFF3D6; form tips — Vengeance #EB5C38, Truth #59B8F2,
Freedom #73E085 (La Forma's own colours, from
`scripts/scroller/la_forma.gd`).

Identity lock (from `assets/portraits/heir.png` and the
Stage-1 masters): young woman, long straight black hair past
the shoulders with the cream rim streak, amber eyes, warm
tan skin, rust-brown long coat with gold trim worn OPEN over
a cream wrap tunic whose panel hangs below the belt, dark
pants, brown boots, diagonal chest strap. The scroller's old
placeholder colours (teal coat, orange scarf) are retired —
they contradicted both the bust and `content.gd`.

## 4. Canvas & silhouette contract

- Frame canvas 64×64 for the hero (~53 px of figure: the
  "48 px class" with hat/hair headroom). Ground line at
  canvas y=58; body centre x=32; facing +x (engine flips).
- The sprite node sits at (0, −2) in player space, so the
  ground line lands exactly on the collision box's feet
  (y=+24) and the head top at y≈−29.
- Chunky proportions: head ≈ 11×13 px (about 1/4 of figure
  height), coat mass wide, weapon readable at a glance.
- Every frame: 1 px outline in the outline colour, no
  antialiasing, palette colours only. The rig enforces this
  (a stray colour fails its run).
- The aiming arm is NOT in the body frames. It is the gun
  sprite on the player's arm node, which the code rotates
  for 8-way aim; body frames carry the far arm only. Gun
  canvases are 56×20 with the grip at (4, 10), placed at
  arm-space (−4, −10), uncentered.

## 5. Animation contract

Names are law — code (`scroller_player.gd`) and the
`.aseprite` tags use exactly these:

| Anim | Frames | FPS | Loop | Notes |
|---|---|---|---|---|
| idle | 6 | 8 | yes | breathe: ±1 px bob, hair/coat sway, detuned |
| run | 10 | 16 | yes | parametric stride, hair streams, coat flares, far arm swings against the near leg |
| aim_up | 2 | 6 | yes | torso brace; the arm node carries the aim |
| crouch | 4 | 6 | yes | deep kneel, coat pools behind |
| jump | 3 | 12 | no | frame-picked by code: rise / apex / fall by vertical velocity |
| shoot | 2 | 24 | no | 1 px recoil + recover; muzzle flash is a separate sprite, 45 ms, form-tinted |
| shoot_up | 2 | 24 | no | aim_up base + recoil |
| dodge | 6 | 20 | no | anticipation squash, one deep-tuck pose rotated about (32, 44), recover |
| shift | 6 | 20 | no | squash → coat flare → full-silhouette flash (#FFF3D6, the shift snap) → smear → overshoot settle |
| hurt | 2 | 12 | no | recoil back, head snap |
| death | 6 | 10 | no | stagger → knees → backward fall → lying settle |

Acting rules (sprite-acting skill): primary motion first and
readable as silhouette; one anticipation per action;
secondary parts (hair, coat tails) lag the body; ambient
breathing runs under everything, never perfectly periodic.

State priority in code: death > shift > hurt > dodge >
crouch > air > run > shoot/aim > idle.

Known Stage-1 approximations (honest list, Stage-2 fodder):
death plays over the respawn point (the level respawns
synchronously on `died`; a respawn delay is a level change,
not asset wiring); aim_up changes the torso only slightly —
the arm carries the read; crouch lowers the body inside the
canvas while the code also drops the figure node 7 px, so
the crouch reads deeper than the collision change alone.

## 6. Production route (per asset)

1. **Reference**: high-res generation in the ruled look
   (estate asset factory, SFW lane) for new characters/poses
   — identity anchored on the ruled bust; masters are
   reference, never shipped pixels.
2. **Rig render**: the deterministic part rig
   (`tools/art/rig_hero.py`, converter desp-sprites@1) draws
   frames in the fixed palette. Poses are data (pose tables);
   identity survives because parts, not pixels, are posed.
3. **Aseprite assembly + cleanup** (converter rig2ase@1):
   batch Lua under isolated HOME/XDG builds `hero.aseprite`
   (tags, durations, palette), exports the sheet + JSON;
   palette exported via Lua `Palette:saveAs`. Cleanup rules:
   palette-only colours, outline present, no trimmed frames,
   durations from the rig's table. Aseprite 1.3.18.6.
4. **Engine resource**: `tools/art/build_spriteframes.py`
   turns the sheet JSON into `hero_frames.tres`.
5. **Provenance**: every shipped file gets a D-865 record in
   `assets/ASSET-RECORDS.json` at birth, status `candidate`.
   Keeper status is the Owner's eye only.

Enemies (Stage 2) reuse this route: their own palette block
appended to the family palette discipline, same canvas for
humanoids, same tag names where the behaviour matches.

## 7. What Stage 1 deliberately did not touch

`Figure.gd` (the duel scenes' code-drawn figure) still draws
the heir and duelists as polygons — the duel presentation is
a separate stage. Enemy figures in the scroller are still
code-drawn (Stage 2). The town backdrop is still flat
silhouette shapes (Stage 3 environment family).
