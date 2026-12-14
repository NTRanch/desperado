# Desperado — design (jam cut)

Lead concept for GitHub Game Off 2026, cut to the jam's winning
formula: one strong mechanic, one compact space, depth through
secrets/replay/mastery, polish everywhere. The larger adventure
RPG this premise could grow into is explicitly out of scope for
the jam build.

## Fiction

- Protagonist: the Adler heir, framed ~~at 19~~ for the mass murder
  of his family by an agent of the Morrow Combine, a corporate
  arms conglomerate that arms all sides for profit and wanted to
  eliminate independent gunsmiths who would not fall in line.
  *Correction (2026-12-03, adaptation tranche T1): "at 19" is
  struck — the shipped dialogue (scripts/content.gd) fixes the
  framing at age nine, ten years before the game's present;
  the reconciled cast record is T1-RECORD.md in the adaptation
  design workdir. The heir's pinned present-day age is 19.*
- The family's art: hybrid magic gunsmithing that creates
  **Deseos** — guns aligned to their smith's deepest desire,
  powered by strength of will.
- The treasured secret: **the Desperado**, a magic-tech gun that
  fluidly changes shape — dual pistols, Gatling gun, rifle,
  scatter/rocket forms — wielded through gun-kata martial arts.
- Mission: return to San Aurelia and face the framing agent.

## Theme — SHIFT (Game Off 2026; Owner-ruled fit, D-403)

The jam theme is **SHIFT**, and it is not decoration on this
design — it is the design, named. Four layers, all inside the
existing cut; the theme adds no content, only law:

1. **The mechanic is the theme.** Spending a Beat to morph
   the Desperado mid-combo is, in fiction and in the HUD,
   **the Shift**. The dodge/parry window and the shift window
   are the same beat: you shift *on* the beat, at the last
   instant, or the kata breaks. Player-facing verb: SHIFT.
   The combo counter is the **Shift chain**; the current form
   is the **Shift state**.
2. **The town shifts.** San Aurelia sits on a fault in the
   Deseos' magic, left by the night of the murders. The three
   passes are the block's three **Shifts** — Dusk Shift,
   Midnight Shift, Dawn Shift. Each duel's climax triggers the
   next Shift: gates open and close, the water tower's
   sightline rotates, stalls and witnesses move, patrol routes
   re-draw. One geometry skeleton, three shifted states.
3. **The story shifts.** The false witness's account *changes*
   between Shifts; the investigation loops compare shifted
   testimony, and the Truth morph exposes the seams where the
   versions disagree. The boss's three phases are his three
   shifts of form and style. The endings are the stance the
   heir finally shifts into — and stays.
4. **The presentation shifts.** One signature effect, the
   **shift snap** (silhouette smear, palette swap, a single
   drum Beat), spent on every morph, pass transition, and boss
   phase change — one effect vocabulary everywhere, so the
   juice budget concentrates instead of spreading. The palette
   itself shifts per pass: sunset, midnight, dawn.

NG+ "High Noon" is the block locked in a fourth, hardest
Shift — the same remix plan, now theme-native.

## Structure

- Three passes over one town block: dusk, midnight, dawn.
- Three duels: Combine enforcer, false witness, framing agent
  (boss, three phases — each phase answers one morph and
  punishes one-note play).
- Short investigation loops between duels in the same plaza;
  one reused flashback room (the workshop, ten years ago),
  re-lit and re-voiced per pass.
- Endings (short tableau + a few lines): Revenge, Truth,
  Freedom, Release — decided by the final desire stance plus
  secrets found.

## La Forma (the mechanic)

- Last-instant dodge/parry earns a **Beat**.
- Beats are spent to **Shift** — morph the Desperado
  **mid-combo** (see Theme — SHIFT).
- Morphs are expressions of one system, not three systems:
  Vengeance (pressure), Truth (exposure), Freedom (position).
- The player's skill is choosing the desire that fits the
  moment while keeping the kata flowing.

## Wild Arms inheritance — one ARM, shifting (Owner-ruled, D-1163)

Reference: Wild Arms 3 (Media Vision, 2002) — the ARM /
Medium / Force system, adapted, not copied. Wild Arms spreads
identity across a party: each Drifter owns one ARM for the
whole game — never replaced, only upgraded — and borrows an
elemental alignment from equippable Guardian mediums.
Desperado inverts both halves. One heir, one ARM; the
alignment is not borrowed from a stone, it is the smith's
desire made metal. A party's worth of ARMs lives inside a
single weapon:

- **The forms are the party.** Vengeance is the Gatling
  gunner, Truth the sniper, Freedom the fast gun — three
  distinct ARM identities (the WA3 seats: Virginia's twin
  guns, Clive's rifle, Jet's machine gun), reached by SHIFT
  instead of by switching characters.
- **Each form carries an element** (the medium half,
  internalized). Vengeance — **fire** (Moor Gault's seat:
  attack, criticals). Truth — **water** (Schturdark's seat:
  its Arcana literally include Analyze; Truth exposes weak
  points and the one Deseo cache). Freedom — **wind**
  (Fengalon's seat: speed, initiative, position). The carry
  state is unaligned — the ARM at rest. Enemies and duelists
  lean to an element per pass; striking with the opposing
  element bites, striking with the same element blunts
  (WA2's opposition rule is the reference point). SHIFT
  choice gains a tactical read on top of the kata: shift
  *against* what faces you. The boss's three phases each
  answer one morph — now also one element.
- **Each form keeps its own attribute package** (the ARM
  half), WA3's five ARM stats in run-and-gun terms:
  **SHT** per-shot power, **HIT** spread/accuracy per
  pellet, **BLT** magazine before reload, **WGT** shift
  weight (chain-window length / Beat efficiency through
  the form — WA's Gatling rule: the lighter the ARM, the
  cheaper the chain), **CRT** critical chance (a critical
  lands the full attack, every pellet). Forms start with
  deliberate flaws, as WA3's ARMs do: Vengeance heavy and
  wild, Truth precise and starved for bullets, Freedom
  light and modest.
- **The workshop is the ARMsmith.** Between passes the heir
  works at the family bench: a fixed, capped budget of
  upgrades (WA3's cap is 15 per ARM; here 15 across the
  whole gun, earned from duels and the hidden Deseo caches)
  distributed per form across the five attributes, cost
  escalating per step. **Initialize** wipes the build back
  to stock at the bench, no refund — respec is a decision,
  not a dial. This is a bench, not an economy: no currency,
  no grind, no drops; the cut list's "no crafting, no
  inventory economy, no skill tree" stands.
- **Beats are Force.** WA's Force gauge fills through
  fighting and gates its abilities at thresholds; Beats are
  earned by last-instant play and spent on the Shift, and
  Vengeance's high-chain ramp is the Gatling analogue —
  the whole magazine, chained.

Not taken: party play, turn-based battles, mediums as
equippable items, summons, spell lists. The inversion is
the identity: Wild Arms gives every character one ARM and
a borrowed element; Desperado gives one character every
ARM, and the elements are his own desires.

## The Midnight duel — the false witness (Owner-ruled, D-1166)

DESIGN.md's ladder names three duels; the slice built one
(the framing agent, borrowed at Dusk and again at Midnight
under a recorded design gap in the 2026-11-09 addendum).
This section specifies the Midnight duel of record: the
**false witness**. It supersedes the addendum's placeholder
(a hardened agent at 75 HP); the Dusk slice duel as built
is untouched.

- **The opponent: Mireya Solano, the false witness.** She
  kept the night desk at the telegraph office on the Adler
  block, and her statement — that from the office window
  she saw the heir fire the fatal shots — is the account
  the Combine convicted him with. She was not believed
  because she saw anything; she was believed because
  recording words was her trade. Midnight is her Shift:
  the town-shift law changes her account between passes,
  and at Midnight she walks the block re-telling the new
  version before she tells it at Dawn. The heir catches
  her mid-retelling. The duel decides whether her account
  survives to Dawn: break it at Midnight and the framing
  agent faces the Dawn pass without his witness; lose,
  and the account holds for another telling.
- **Her element is water — Truth's own.** A lie told in
  the language of truth: Schturdark's seat is analysis,
  and her account is built to be analyzed and hold. Under
  the D-1163 opposition rule the read is: **Truth (water)
  is blunted** — the same element cannot cut her; raw
  damage is not how she is beaten with it. **Vengeance
  (fire) bites** — the opposing element; pressure burns
  the account down. **Freedom (wind) is neutral** — no
  bite, no blunt; the positional answer. This duel is the
  first place the opposition rule gets teeth, and its
  lesson is the theme's: sit in one form and she outlasts
  you; read her and SHIFT. (Opposition arithmetic, fixed
  here for duels: a biting hit deals ×2, a blunted hit
  deals ×½ rounded down to a minimum of 1 per hit;
  opposition and the Truth mark's ×3 never stack — the
  larger multiplier applies.)
- **Her patterns** (fixed order, as the Dusk duel teaches
  its rhythm; 0.6 s between patterns):
  1. **Cross-examination** — a staggered fan of 5 slow
     bolts (380 px/s, 1 damage, parryable) that converge
     on the line the player held when the fan opened:
     movement answers it, standing still is cross-examined.
     From the second composure cycle on, each fan bolt
     **echoes**: it repeats once, 0.6 s later, along the
     same line at the same speed — her story repeats
     itself, and the repeat is a live claim like any other.
  2. **The Perjury Step** — she was never there: a 0.3 s
     shift-snap shimmer at the far arena anchor, then she
     snaps to it, breaking aim and line. The snap path
     deals no damage; her danger is all in the telling.
     Freedom's spread and burst are the positional answer.
  3. **The Recitation** — her signature, and the duel's
     Beat heart. She roots for 1.2 s and re-states her
     account whole. At its end she releases a radial burst
     of 8 bolts (340 px/s, 1 damage) — the story, all at
     once — which the player dodges or parries for Beats
     under the standing scan.
- **The Seam — the duel's distinct mechanic.** While she
  recites, the account is open and its seams show. A
  **Truth** hit landed during the Recitation deals its
  blunted damage as usual — and **tears a seam**: the
  mark applies, one layer of her **composure** (3 layers)
  is torn, and the tear pays +1 Beat on the spot (exposure
  is Forma play). When the third seam tears she is
  **Exposed** for 6 s: a broken story has no element to
  hide behind — opposition is suspended, every form deals
  as if biting (×2), she fires nothing, and the break
  pays +2 Beats once. She then composes a new account:
  composure restores to 3 and the echo joins her fan.
- **Numbers.** Her HP is **90** (Dusk's gate duel: 60).
  Player terms are the standing ones: 10 HP, Beats cap 8,
  SHIFT costs 1 Beat inside the 1.0 s chain window. Her
  bolts deal 1 damage; she has no charge and no contact
  attack — unlike the framing agent, she never touches
  the heir; she testifies at him.
- **Win / lose.** Win: **MIDNIGHT SHIFT CLEAR**, and two
  unlocks — her testimony is withdrawn from the fiction
  (the Dawn boss fight inherits a `witness_broken` flag;
  spending it is the Dawn design's business), and the
  duel pays **3 ARMsmith upgrade points**. The budget
  split is fixed here against the D-1163 cap: each duel
  pays 3 and each hidden Deseo cache pays 1 — 3 duels +
  6 caches = 15, the whole budget, no other sources.
  (A cache's upgrade point is a full-entry layer on top
  of its standing +3 Beat payout; the slice is unchanged.)
  Lose: the heir falls and respawns under the standing
  rules, the duel and her composure reset, no points are
  paid — her account holds for another telling, and the
  retry is the loop.

**Implementation notes** (for the gameplay lanes; this
section is design, not code):

- A new duelist on the ScrollerEnemy base (a FalseWitness
  class), spawned by the Midnight level in place of the
  borrowed framing agent; `MIDNIGHT_BOSS_HP` and the
  addendum's gap note are retired by this design. Arena:
  the landed Midnight gate arena at the street's end,
  unchanged, plus two Perjury Step anchors at its thirds;
  she fights on the street line, no rooftop phase.
- New behaviors: the opposition damage hook (shared with
  the D-1163 implementation — owned there, consumed
  here); the composure/seam state (recitation window,
  Truth-hit detection inside it, Exposed state); the fan,
  echo, and radial-burst bolt variants; the telegraphed
  snap reposition, reusing the shift-snap effect
  vocabulary.
- Smoke shape: extend the Midnight section of the
  headless smoke in its existing check style — the
  witness spawns at 90 HP with composure 3 and the gates
  lock; opposition checks (a Vengeance hit bites ×2, a
  Truth hit blunts); a Truth hit inside a forced
  recitation tears a seam and pays a Beat; three tears
  trigger Exposed; her defeat clears into MIDNIGHT SHIFT
  CLEAR and pays the 3 upgrade points. Dusk's checks are
  untouched.

Not taken, not changed: the cut list stands — no party,
no turn-based battles, no medium items, no summons, no
spell lists. The other two duels are untouched (the
enforcer remains a full-entry duel; the framing agent
remains the Dawn boss of three phases, and the slice's
Dusk gate duel as built). Testimony and dialogue systems
remain full-entry work, out of the slice loop: this duel
is a gate encounter in motion — her account is told in
patterns, not cutscenes. Pass chaining remains unbuilt.

## Cut list (explicit)

No open world, no party, no crafting, no inventory economy, no
skill tree, no second town, no full action-RPG system stack,
and no full 3D non-photorealistic rendering inside the jam
month. Those remain north-star references for a later
Desperado, not this entry.

## Media-generation experiment

Every generated keeper/reject records: prompt, model/settings,
what was kept, and what the iteration fixed (readability, morph
telegraphs, character consistency). Audio is produced silently
and gated by the Owner's ear.
