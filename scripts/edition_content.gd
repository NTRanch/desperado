class_name EditionContent
extends RefCounted
## All NSFW-edition scaffolding data for Desperado, as data.
##
## Contract: pure data + lookups; no scene access, no state — the
## same contract content.gd carries for the SFW core. This file is
## the edition's scene-slot registry: the mechanical skeleton the
## content tranches fill. Tranche T2 authors NO scene content:
## every slot is a named empty (no CG, no dialogue, and the F5
## per-duelist kink register is an empty string — the specific
## assignments are an open design task for the design tranche;
## none are invented here).
##
## Governance: docs/EDITION-DESIGN.md (forks F1–F7c) and
## docs/CAST-CANON.md (pinned cast + frozen exclusions). Partner
## ids are content.gd character ids. First-build scene roster is
## the Heir + Juno Calloway ("witness") only; Marlow ("enforcer")
## and Rook ("captain") slots exist as named empties for their
## follow-on arcs and are never offered by this build. Agent
## Renata Crowe ("agent") has NO slot and never will under this
## record — she appears below only as an exclusion marker, and
## the registry validator refuses any slot naming her. Mother
## Adler ("mother") and all flashback material are permanently
## excluded the same way.

# -- Duel outcomes (the F2 carrier vocabulary) ---------------------------
# Recorded from duelist.gd's own signals: "defeated" emits on a
# kill, "yielded" on a surrender (the yield/spare grammar).

const OUTCOME_DEFEATED: String = "defeated"
const OUTCOME_YIELDED: String = "yielded"

# -- Scene partners ---------------------------------------------------------

## Partners a first-build slot may name (CAST-CANON first-build
## roster: Juno Calloway only; the Heir is the protagonist in
## every slot and is not listed as a partner).
const FIRST_BUILD_PARTNERS: Array[String] = ["witness"]

## Partners any slot may name in this registry (first-build plus
## the age-eligible follow-on duelists).
const ELIGIBLE_PARTNERS: Array[String] = ["witness", "enforcer", "captain"]

## Exclusion markers. These are NOT slots and carry no content:
## they exist so the validator can prove the exclusions are
## recorded, and so any future slot naming one of these ids is
## refused by name.
const EXCLUDED_PARTNERS: Dictionary = {
	"agent": {
		"name": "Agent Renata Crowe",
		"marker": "excluded_pending_ruling",
		"reason": "F3 flagged for later; any inclusion needs its own writing ruling under EDITION-DESIGN §5. Her crimes are villainy, never scene material.",
	},
	"mother": {
		"name": "Mother Adler",
		"marker": "excluded_permanent",
		"reason": "EDITION-DESIGN §5: flashback-only character; permanently excluded, no exceptions.",
	},
}

## Substrings no slot field may ever reference: the flashback
## period is excluded material (EDITION-DESIGN §5), so no slot
## id, dialogue key, CG path, or location may point at it.
const FORBIDDEN_REFERENCES: Array[String] = ["flashback", "mother"]

# -- Scene slots --------------------------------------------------------------
# Trigger kinds:
#   "duel_outcome" — duel_outcomes[duelist] == outcome
#   "testimony"    — every testimony beat seen (testimony_count >= 2)
#   "exploration"  — cache_id among the caches found (F2 garnish)
# Any trigger may also carry "requires_outcome": {duelist, outcome},
# an additional duel-outcome condition (e.g. the partner must have
# yielded — and therefore still be in San Aurelia — for the slot
# to exist at all).

const SCENE_SLOTS: Array[Dictionary] = [
	{
		"id": "juno_post_yield",
		"partner": "witness",
		"first_build": true,
		"trigger": {"kind": "duel_outcome", "duelist": "witness", "outcome": "yielded"},
		"location": "plaza",
		"kink_register": "",
		"cg": "",
		"dialogue_key": "",
		"status": "empty",
	},
	{
		"id": "juno_testimony_turn",
		"partner": "witness",
		"first_build": true,
		"trigger": {
			"kind": "testimony",
			"requires_outcome": {"duelist": "witness", "outcome": "yielded"},
		},
		"location": "plaza",
		"kink_register": "",
		"cg": "",
		"dialogue_key": "",
		"status": "empty",
	},
	{
		"id": "juno_cache_secret",
		"partner": "witness",
		"first_build": true,
		"trigger": {
			"kind": "exploration",
			"cache_id": "cache_saloon",
			"requires_outcome": {"duelist": "witness", "outcome": "yielded"},
		},
		"location": "saloon",
		"kink_register": "",
		"cg": "",
		"dialogue_key": "",
		"status": "empty",
	},
	{
		"id": "marlow_post_duel",
		"partner": "enforcer",
		"first_build": false,
		"trigger": {"kind": "duel_outcome", "duelist": "enforcer", "outcome": "defeated"},
		"location": "plaza",
		"kink_register": "",
		"cg": "",
		"dialogue_key": "",
		"status": "empty",
	},
	{
		"id": "rook_post_duel",
		"partner": "captain",
		"first_build": false,
		"trigger": {"kind": "duel_outcome", "duelist": "captain", "outcome": "defeated"},
		"location": "water_tower",
		"kink_register": "",
		"cg": "",
		"dialogue_key": "",
		"status": "empty",
	},
]

## Testimony beats in the shipped loop (testimony_1 + testimony_2).
const TESTIMONY_BEATS: int = 2


## Returns the slot with this id, or an empty Dictionary.
static func slot_by_id(slot_id: String) -> Dictionary:
	for slot: Dictionary in SCENE_SLOTS:
		if String(slot["id"]) == slot_id:
			return slot
	return {}


## Slots whose trigger conditions the run snapshot satisfies and
## that have not been presented yet, in registry order. Only
## first-build slots are offered by this build; follow-on slots
## stay named empties in the registry. Snapshot keys:
## duel_outcomes (Dictionary), testimony_seen (int count),
## caches_found_ids (Array of String).
static func available_slots(snapshot: Dictionary, seen: Array) -> Array[String]:
	var outcomes: Dictionary = snapshot.get("duel_outcomes", {})
	var testimony_seen: int = int(snapshot.get("testimony_seen", 0))
	var caches: Array = snapshot.get("caches_found_ids", [])
	var offered: Array[String] = []
	for slot: Dictionary in SCENE_SLOTS:
		if not bool(slot["first_build"]):
			continue
		var slot_id: String = String(slot["id"])
		if seen.has(slot_id):
			continue
		if _trigger_met(slot["trigger"], outcomes, testimony_seen, caches):
			offered.append(slot_id)
	return offered


static func _trigger_met(trigger: Dictionary, outcomes: Dictionary, testimony_seen: int, caches: Array) -> bool:
	if trigger.has("requires_outcome"):
		var req: Dictionary = trigger["requires_outcome"]
		if String(outcomes.get(String(req["duelist"]), "")) != String(req["outcome"]):
			return false
	match String(trigger.get("kind", "")):
		"duel_outcome":
			return String(outcomes.get(String(trigger["duelist"]), "")) == String(trigger["outcome"])
		"testimony":
			return testimony_seen >= TESTIMONY_BEATS
		"exploration":
			return caches.has(String(trigger["cache_id"]))
	return false


## Gallery entries (F6): one per registered slot, in registry
## order. Entry state derives from the persisted record: a slot
## is "seen" if a previous run presented it, else "empty". The
## gallery itself is locked unless the save carries the NG+
## unlock — game.gd enforces that; this function only shapes the
## listing.
static func gallery_entries(persisted_scenes_seen: Array) -> Array[Dictionary]:
	var entries: Array[Dictionary] = []
	for slot: Dictionary in SCENE_SLOTS:
		var slot_id: String = String(slot["id"])
		entries.append({
			"slot_id": slot_id,
			"partner": String(slot["partner"]),
			"first_build": bool(slot["first_build"]),
			"state": "seen" if persisted_scenes_seen.has(slot_id) else "empty",
		})
	return entries


## The §5 exclusion gate, as data validation. Returns an Array of
## violation strings (empty = the registry is clean). Refuses, by
## name: slots naming an excluded partner; slots naming a partner
## outside the eligible set; first-build slots naming anyone but
## the first-build roster; any slot field referencing forbidden
## (flashback-period) material; a slot whose dialogue key resolves
## to shipped flashback dialogue; duplicate ids; unknown trigger
## kinds; duel triggers naming a duelist who does not exist; a
## missing kink_register field (F5 slots must exist as named
## fields, empty or — in a later tranche, under its own design
## record — assigned); an "empty" status carrying content; and a
## registry whose exclusion markers have been removed.
static func validate_registry(slots: Array, excluded: Dictionary) -> Array[String]:
	var violations: Array[String] = []
	for marker_id: String in ["agent", "mother"]:
		if not excluded.has(marker_id):
			violations.append("exclusion marker missing: " + marker_id)
	var duel_ids: Array[String] = []
	for duel: Dictionary in Content.DUELS:
		duel_ids.append(String(duel["id"]))
	var seen_ids: Array[String] = []
	for slot: Dictionary in slots:
		var slot_id: String = String(slot.get("id", ""))
		if slot_id == "":
			violations.append("slot with empty id")
			continue
		if seen_ids.has(slot_id):
			violations.append("duplicate slot id: " + slot_id)
		seen_ids.append(slot_id)
		var partner: String = String(slot.get("partner", ""))
		if excluded.has(partner):
			violations.append("slot %s names excluded partner %s" % [slot_id, partner])
		if not ELIGIBLE_PARTNERS.has(partner):
			violations.append("slot %s names ineligible partner %s" % [slot_id, partner])
		if bool(slot.get("first_build", false)) and not FIRST_BUILD_PARTNERS.has(partner):
			violations.append("slot %s is first-build but names %s" % [slot_id, partner])
		for field: String in ["id", "dialogue_key", "cg", "location"]:
			var value: String = String(slot.get(field, ""))
			for forbidden: String in FORBIDDEN_REFERENCES:
				if value.to_lower().contains(forbidden):
					violations.append("slot %s field %s references forbidden material: %s" % [slot_id, field, value])
		var dialogue_key: String = String(slot.get("dialogue_key", ""))
		if dialogue_key != "" and not Content.dialogue(dialogue_key).is_empty():
			violations.append("slot %s dialogue key resolves to shipped dialogue: %s" % [slot_id, dialogue_key])
		if not slot.has("kink_register"):
			violations.append("slot %s has no kink_register field" % slot_id)
		if String(slot.get("status", "")) == "empty":
			if String(slot.get("cg", "")) != "" or dialogue_key != "":
				violations.append("slot %s is marked empty but carries content" % slot_id)
		var trigger: Dictionary = slot.get("trigger", {})
		match String(trigger.get("kind", "")):
			"duel_outcome":
				if not duel_ids.has(String(trigger.get("duelist", ""))):
					violations.append("slot %s trigger names unknown duelist" % slot_id)
			"testimony", "exploration":
				pass
			_:
				violations.append("slot %s has unknown trigger kind" % slot_id)
	return violations
