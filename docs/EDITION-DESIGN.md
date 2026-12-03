# Desperado NSFW adaptation — design

Owner directive 2026-12-03: adapt Desperado into an NSFW game.
This document designs the adaptation on the census of record
(CENSUS.md, verified against the live repo 2026-12-03). Content
direction is **not** silently picked anywhere in this design:
every fork that decides what the adult game *is* is sectioned in
§6 as a named Owner decision with options and a recommendation.

## 1. Form of the edition, and Bloch posture

- The adaptation is a **separate NSFW edition** of Desperado, not
  a modification of the jam build. ~~The GitHub Game Off entry stays
  exactly as it stands — SFW, public repo, jam record untouched.~~
  *Superseded in its repo aspect 2026-12-03 by the F7 ruling as
  amended and the F7b ruling (§§6–7): the NSFW edition takes over
  the existing desperado repo — which stays public with the NSFW
  version (F7b) — with the SFW jam state first preserved in that
  repo as a tagged, immutable reference.*
- The edition lives **NTRanch-side only** (the repo already sits
  in the NTRanch org). No NSFW content, asset, or text crosses to
  any qompassai surface. Shared material is the SFW core (§5 of
  the census), which flows *from* the jam tree *into* the edition,
  never the reverse.
- The skill of record, `local-desperado`, carries
  `content_label: sfw` for the jam title. The edition needs its
  own label posture (skill amendment or sibling skill, ntranch
  lane) — named here as a follow-on, not done in this lane.
- ~~Edition structure (fork F7, recommendation: separate repo/fork
  under NTRanch, private until its channel package is ready,
  tracking the SFW core by upstream merge).~~ *Superseded
  2026-12-03 by the F7 ruling as amended and the F7b ruling
  (§§6–7): no separate repo — the edition takes over the existing
  desperado repo, which stays public with the NSFW version (F7b),
  SFW jam state preserved first as a tagged, immutable reference.*

## 2. Designed-in, not bolted-on: desire is already the mechanic

The adaptation does not import a foreign adult layer. The game's
own metaphysic does the work:

- **Deseos are desire made hardware** — guns "aligned to their
  smith's deepest desire, powered by strength of will". La Forma
  is the discipline of *choosing the desire that fits the moment*.
  The adult layer is that same sentence read at the level of the
  characters instead of the gun: what the heir wants, what the
  people he faces want, and what it costs them to say so.
- **The testimony arc is already an intimacy engine.** Juno's
  story *shifts* between passes; the heir extracts the truth from
  her in stages — confrontation, pursuit, her yielding in the
  duel, her confession. The game's emotional spine is two people
  circling what she saw and what she was paid to say. Adult
  expression grows out of that arc's beats (fork F3), in the
  between-duel scene slots the structure already provides.
- **Yielding is already a system.** `duelist.gd` implements
  surrender (Juno yields at threshold; the signal path is wired;
  a no-kill boss route exists by design). Generalising *spare /
  yield* to every duelist turns duel outcomes into relationship
  state: whom the heir killed, whom he spared, and who therefore
  is still in San Aurelia — and in his night — at the next Shift.
- **The town already has the rooms.** The saloon (porch on the
  plate, cache under its broken piano), the workshop interior,
  the rooftops and the water tower at three hours of one night.
  Scenes stage in the block's existing spaces across its three
  Shifts; no new map is needed for the first arc.

### 2.1 Which systems gain adult expression

- **Relationships (primary).** Post-duel state (killed / yielded /
  spared) + testimony progression become the relationship state
  machine. Scene availability is a function of pass, duel
  outcome, and prior scene choices — all data in the `content.gd`
  pattern, all checkable by the selftest gate.
- **Scenes.** Presented as still CGs + dialogue through the
  existing dialogue player (portraits, speaker lines), staged in
  existing interiors/exteriors per pass. The gameplay sprite
  layer (~48 px Slug-proportioned figures) stays clothed: it
  cannot carry explicit content and should not try — adult
  content lives in the CG/portrait layer where the art pipeline
  is strong.
- **Progression.** Endings are already stance + secrets. Scene
  completion joins *secrets found* as an ending modifier (the
  Release ending's conditions already turn on what the heir
  keeps). NG+ High Noon is the replay carrier (gallery — fork F6).
- **Economy.** None added, deliberately. The jam cut list refused
  an inventory economy and the adaptation honours that refusal:
  the currencies are Beats (combat) and secrets (exploration).
  Adult progression rides duel outcomes, testimony choices, and
  caches — the depth systems the game already has.

### 2.2 Writing posture

Scenes are consent-forward between adults, in fiction as in
production: the yield/spare grammar gives every partner an
in-fiction choice, and scenes are written from that choice.
Crowe's crimes (framing, murder, coercion by the Combine) are
crimes in the fiction — they are not scene material (fork F5
carries the exclusion list).

## 3. Art route for adult assets (estate pipelines of record)

- **Stills/CGs:** the game's own `tools/gen_art.py` pipeline —
  Illustrious-XL-v1.1 on the estate ComfyUI instance — run under
  the standing rule that **ComfyUI NSFW workflows are owned by
  torogao** (workflow definitions, invocation, outputs). Same
  recipe discipline (euler_ancestral/normal, 30 steps, CFG 6.0),
  same art-bible wording laws (`docs/art/STYLE.md`), pass variants
  by `grade_plates.py` re-grade, never new paintings.
- **Portraits:** expression/undress variants through the existing
  portrait pipeline, recorded per-keeper (prompt / model / kept /
  fixed) exactly as the jam media discipline requires.
- **Records:** every new asset enters `ASSET-RECORDS.json` via
  `build_records.py` with the D-865 chain (frozen prompt, model +
  weights hash, seed, file hash). Assets are born `candidate`;
  keeper status is the Owner's eye, unchanged.
- **Animation:** not in the first arc. If animated scenes are
  later commissioned, they reconcile with the estate sex-scene
  construction study (`~/workspace/sex-scene-construction-study-20261203/`:
  `action/1` action-as-data, the ARO-1 arousal layer) before any
  build — that study's adaptation plan is prior art, not a
  parallel track to duplicate.
- **Audio:** any new music/SFX through `gen_music.py` /
  `gen_sfx.py`, files only (AUDIO SILENCE RULE). No voice work is
  designed in; if it is ever proposed it goes through the estate
  voice gates as its own decision.

## 4. Channel / posture check

- **Rating target:** AO / 18+ adults only, itch adult content
  flag set from the page's creation, plus an in-game 18+ age
  gate and content-warning screen at first run (the estate's
  shipped age-gate pattern, as in MoonDeep, is the reference
  implementation shape).
- **Indexing reality (standing planning assumption):** paid
  itch.io NSFW discovery/indexing is unavailable until itch
  announces resumption. The edition's launch therefore routes
  through **festivals + direct channels**, never a pricing flip
  to No Payments for indexing. The existing SFW itch page stays
  SFW; the edition gets its own adult-flagged project page.
- **Festival fit:** adult showcase festivals of the class the
  studio already works (submissions are Owner acts; the plan
  stages packages, it does not submit).
- **Repo posture:** ~~the edition repo is private (or otherwise
  access-controlled) until the Owner rules its channel package;
  the public jam repo never carries adult content, branches
  included.~~ *Superseded 2026-12-03 by the F7 ruling as amended
  (§§6–7): there is no separate edition repo — the edition takes
  over the existing desperado repo, which stays public with the
  NSFW version (F7b), with the SFW jam state first preserved in
  that repo as a tagged, immutable reference. The takeover itself
  is a later act, not part of the design lane.*
- **Licences — what bars adult use:**
  - In-tree: **nothing found.** The estate's all-rights-reserved
    licence covers its own code/text/art; Godot is MIT; SFX are
    estate procedural code; plates/portraits/music are
    estate-generated with full provenance.
  - Verification items (named, not asserted either way — the repo
    records provenance, not licence terms): the **Illustrious-XL-
    v1.1 weights licence** and the **ACE-Step licence**, read for
    commercial adult output before the edition's first commercial
    release. Both are already estate-wide production models; this
    is a read-and-record step in tranche T6, not a design blocker.
- **Disclosure:** the edition's page carries the studio's honest
  AI-use disclosure in the same plain terms as the jam entry's.

## 5. Hard out of scope (not forks — exclusions)

- **The flashbacks.** They depict the heir as a child (nine, per
  the shipped dialogue) with his mother. No adult content, no
  re-framing, no exceptions; Mother Adler, who exists only in
  those memories, is not a scene character.
- **Any character whose adult status is not pinned** in the
  reconciled cast record (tranche T1) — no pin, no scenes.
- **Non-consent as erotic content.** Coercion in the fiction
  (the Combine's, Crowe's) stays villainy, never scene material.
- ~~**The jam build** — untouched, in content and in repo.~~
  *Superseded in its repo aspect 2026-12-03 by the F7 ruling as
  amended and the F7b ruling (§§6–7): the edition takes over the
  existing desperado repo, which stays public with the NSFW
  version (F7b). The jam build's content stands preserved as the tagged,
  immutable SFW reference created before any takeover, so what
  was changed, renamed, and excluded stays auditable.*
- **A currency/inventory economy** — refused by the original cut
  list; the refusal carries.
- **Multiplayer, a second town, the north-star action-RPG stack**
  — the jam cut list carries unchanged.

## 6. Owner decision forks (rule these before build tranches)

*All seven forks RULED 2026-12-03 — see §7 for the walk summary.
Each fork below carries its ruling inline.*

### F1 — Explicitness level
- (a) **Explicit**: full adult scenes; the edition sits in the
  studio's adult catalogue as a peer title.
- (b) **Erotic**: nudity and desire on screen, acts implied /
  fade-to-black.
- (c) **Adult themes only**: romance and tension, no explicit
  content.
- **Recommendation: (a).** The adaptation's fixed costs — age
  gate, separate edition, channel posture, art pipeline — are
  nearly identical at every level; (b) and (c) spend the same
  posture for a title that fits neither the jam catalogue nor
  the adult one. This is a brand call and it is the Owner's.
- **RULED 2026-12-03: (a) Explicit** — full NSFW adaptation.

### F2 — Which mechanic carries the scenes
- (a) **Duel outcomes**: the yield/spare system generalises;
  scenes are post-duel consequences and testimony payoffs.
- (b) **A new relationship meter** accumulated across testimony
  loops.
- (c) **Exploration**: scenes as secrets, cache-class rewards.
- **Recommendation: (a), garnished with (c).** (a) is the
  designed-in route — the machinery exists and the fiction
  already runs on it. (b) invents a system in the spirit of what
  the cut list refused. (c) alone would make scenes collectibles;
  as garnish it rewards the Truth-form exploration the game
  already teaches.
- **RULED 2026-12-03: (a) duel outcomes + (c) exploration** —
  duel outcomes and exploration carry the content (the
  recommendation as presented).

### F3 — Scene partners / cast scope
- (a) **Juno-centred**: one full arc for Juno Calloway, the false
  witness — the testimony spine made adult.
- (b) **Juno + Marlow + Rook**: arcs for the three duelists who
  survive their duels with dialogue already written.
- (c) **Full cast incl. Crowe.**
- **Recommendation: (a) for the first build, expansion on
  evidence.** Juno's arc is the fiction's load-bearing wall.
  Crowe is named separately inside (c) because any Crowe content
  carries the framing/coercion shadow — if (c) is ever ruled, it
  needs its own writing ruling under §5's exclusions, not a
  blanket yes.
- **RULED 2026-12-03: Juno-role first** — the first build is the
  Juno Calloway arc (option (a)'s scope). **The Crowe role is
  flagged for later**: not ruled in, and any later inclusion
  still needs its own writing ruling under §5's exclusions, per
  the note above. Cast names per the renames in §7.

### F4 — Protagonist definition
- (a) **Keep the fixed heir** (male, authored, as written).
- (b) Player-chosen protagonist.
- **Recommendation: (a).** The fiction is character-authored —
  the frame, the family, the kata are his. (b) roughly doubles
  scene-art cost and dilutes the authored arc.
- **RULED 2026-12-03: (a)** — keep the fixed heir as protagonist
  (not player-created).

### F5 — Theme / kink scope
- (a) **Vanilla + the power-exchange colouring native to the
  duel/yield grammar** (dominance earned and surrendered in the
  fiction's own terms, consent-forward per §2.2).
- (b) Vanilla only.
- (c) A wider kink menu — would need its own design pass.
- ~~**Recommendation: (a).** It is the scope the fiction itself
  proposes.~~ *Adopted as amended 2026-12-03 — see the ruling
  below; (a) alone no longer states the scope.* The §5 exclusion
  list binds at every option.
- **RULED 2026-12-03: (a) as amended by the Owner** — vanilla
  core + power-exchange colouring, **plus distinct kinks beyond
  power-exchange**, shaped as per-duelist variety: each of the
  four duelists carries a different register. **Open design
  task:** the specific per-duelist kink assignments are left to
  the design tranche to propose; none are recorded here. The §5
  exclusion list binds unchanged.

### F6 — Gallery / replay
- (a) **Scene gallery unlocked in NG+ High Noon.**
- (b) No gallery; scenes replay only by replaying the night.
- **Recommendation: (a).** Replay depth is the design's stated
  depth strategy, and High Noon is its built carrier.
- **RULED 2026-12-03: (a)** — the scene gallery unlocks in
  New Game+ ("High Noon").

### F7 — Edition structure
- (a) **Separate repo/fork under NTRanch**, private, tracking
  the SFW core by upstream merge.
- (b) A branch in the public jam repo — **not recommended in
  any framing**: the public jam source must not carry adult
  content.
- (c) Adult content as a patch/overlay applied to the SFW build.
- ~~**Recommendation: (a).** Clean Bloch line, clean channel
  posture, and the SFW core stays the single source of the
  shared systems. (c) leaks adult assets into the SFW artefact's
  distribution path.~~ *Superseded 2026-12-03 by the Owner's
  amended ruling below.*
- **RULED 2026-12-03, as amended by the Owner: the NSFW version
  replaces the SFW version repo-wise** — the adaptation takes
  over the existing desperado repo rather than getting a
  separate new repo; none of options (a)–(c) as written states
  this. **Safeguard (part of the ruling):** before any takeover,
  the SFW jam state is preserved in that repo as a tagged,
  immutable reference (tag + release note), so the provenance
  trail — what was changed, renamed, and excluded — stays
  auditable. **The takeover itself is not part of the design
  lane**; this record carries the ruling and the safeguard only.
- **RULED 2026-12-03 (F7b, follow-up to F7): on the takeover,
  the repo stays public with the NSFW version.** Pax had
  recommended the repo go private under NTRanch; the Owner
  overruled. This resolves the public-visibility question the
  F7 write-up flagged as open: the safeguard tag preserves the
  SFW jam state, and the repo's public surface carries the NSFW
  version after the takeover.

## 7. Decision walk summary (Owner rulings, 2026-12-03)

All seven forks in §6 were ruled by the Owner on 2026-12-03.
The rulings, in one place:

- **F1 — Explicitness: Explicit.** Full NSFW adaptation.
- **F2 — Carrier: duel outcomes + exploration** carry the
  content.
- **F3 — Cast order: Juno-role first; the Crowe role is flagged
  for later** (not ruled in; any later inclusion needs its own
  writing ruling under §5's exclusions).
- **F4 — Protagonist: the fixed heir** (not player-created).
- **F5 — Theme: vanilla core + power-exchange colouring, as
  amended by the Owner** — distinct kinks beyond power-exchange
  are added, shaped as per-duelist variety (each of the four
  duelists carries a different register). The specific
  per-duelist assignments are an open design task for the design
  tranche to propose; none are recorded in this document.
- **F6 — Gallery: unlocks in New Game+ ("High Noon").**
- **F7 — Edition: as amended by the Owner — the NSFW version
  replaces the SFW version repo-wise.** The adaptation takes
  over the existing desperado repo rather than getting a
  separate new repo. Safeguard: before any takeover, the SFW jam
  state is preserved in that repo as a tagged, immutable
  reference (tag + release note), so the provenance trail (what
  was changed, renamed, and excluded) stays auditable. The
  takeover itself is not part of the design lane.
- **F7b — Repo visibility on takeover: the repo stays public
  with the NSFW version** (Owner ruling 2026-12-03, overruling
  Pax's recommendation of private). This resolves the
  public-visibility question left open by F7.
- **F7c — Channel posture:** ~~ADOPTED as written in §4 — a
  separate adult-flagged itch page alongside the SFW page~~
  (struck 2026-12-03 14:08 PT, minutes after recording: the
  Owner rejected the separate-page posture in the same breath).
  **Corrected ruling (Owner, 2026-12-03 14:08 PT): NSFW
  posture only** — one channel posture, the adult-flagged
  NSFW version; no separate SFW page is maintained alongside,
  consistent with F7's repo takeover.

### Renames (Owner ruling, accepted 2026-12-03)

- **Juno Calloway** — the false-witness duelist, first-build arc
  (F3).
- **Agent Renata Crowe** — the Combine agent, flagged for later
  (F3). **Writing ruling DEFERRED by the Owner 2026-12-03
  14:55 PT: the form of Crowe's duel content (villain-only vs
  a consent-forward scene under the §5 fence) is ruled when
  her arc is actually written, with a draft in hand. Until
  then she remains scene-excluded; the §5 exclusions stand
  unchanged.**
- Vex Marlow and Captain Rook are unchanged.

**Provenance note (the only place the old names appear in this
record):** the source material names the two renamed characters
Pella Quinn and Agent Sable. Those are the source material's
names; they were replaced by the names above by Owner ruling,
2026-12-03, and are recorded here solely so the rename stays
auditable against the source.

### Hard prerequisites — confirmed unchanged

The walk changed none of the hard prerequisites:

- **T1 age reconciliation/pinning comes before any build.** No
  character enters scene material without a pinned adult status
  in the reconciled cast record (§5).
- **Flashback material is permanently excluded**, regardless of
  any fork (§5): no adult content, no re-framing, no exceptions.
