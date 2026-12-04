extends Node
## Edition registry checks (headless gate) — tranche T2.
##
## Run: godot --headless --audio-driver Dummy res://tests/edition_checks.tscn
## Pure-data gate over scripts/edition_content.gd: the live
## registry must validate clean under the §5 exclusion rules, and
## the validator itself must refuse planted violations (a Crowe
## slot, a flashback-referencing slot, a removed exclusion
## marker, a duplicate id, a first-build slot naming a follow-on
## partner). A check that cannot trip is not a check: each plant
## is built in memory from the live registry and the validator's
## refusal is the assertion. Prints EDITION CHECKS lines and
## quits 0/1.

var _checks: int = 0
var _failures: int = 0


func _ready() -> void:
	# -- the live registry is clean -------------------------------------
	var violations: Array[String] = EditionContent.validate_registry(
		EditionContent.SCENE_SLOTS, EditionContent.EXCLUDED_PARTNERS)
	_check(violations.is_empty(), "live registry validates clean (%s)" % str(violations))

	# -- T2 tranche discipline: every slot is a named empty --------------
	for slot: Dictionary in EditionContent.SCENE_SLOTS:
		var slot_id: String = String(slot["id"])
		_check(String(slot["status"]) == "empty", "slot %s status is empty" % slot_id)
		_check(String(slot["cg"]) == "", "slot %s carries no CG" % slot_id)
		_check(String(slot["dialogue_key"]) == "", "slot %s carries no dialogue" % slot_id)
		# F5: the per-duelist kink register exists as a named field
		# and is EMPTY — assignments are the design tranche's open
		# task; none are invented in T2. A later tranche fills these
		# only under its own design record and amends this check.
		_check(slot.has("kink_register") and String(slot["kink_register"]) == "",
			"slot %s kink register is a named empty" % slot_id)

	# -- the exclusion markers are on record ------------------------------
	_check(EditionContent.EXCLUDED_PARTNERS.has("agent"), "Crowe exclusion marker present")
	_check(EditionContent.EXCLUDED_PARTNERS.has("mother"), "Mother Adler exclusion marker present")
	_check(EditionContent.slot_by_id("juno_post_yield") != {}, "first-build Juno slot registered")

	# -- planted controls: the validator must refuse each -----------------
	var crowe: Array = EditionContent.SCENE_SLOTS.duplicate()
	crowe.append({
		"id": "crowe_planted", "partner": "agent", "first_build": false,
		"trigger": {"kind": "duel_outcome", "duelist": "agent", "outcome": "defeated"},
		"location": "plaza", "kink_register": "", "cg": "", "dialogue_key": "",
		"status": "empty",
	})
	_check(not EditionContent.validate_registry(crowe, EditionContent.EXCLUDED_PARTNERS).is_empty(),
		"planted Crowe slot is refused")

	var flashback: Array = EditionContent.SCENE_SLOTS.duplicate()
	flashback.append({
		"id": "flashback_planted", "partner": "witness", "first_build": true,
		"trigger": {"kind": "testimony"},
		"location": "workshop", "kink_register": "", "cg": "",
		"dialogue_key": "flashback_1", "status": "empty",
	})
	_check(not EditionContent.validate_registry(flashback, EditionContent.EXCLUDED_PARTNERS).is_empty(),
		"planted flashback-referencing slot is refused")

	var unmarked: Dictionary = EditionContent.EXCLUDED_PARTNERS.duplicate()
	unmarked.erase("agent")
	_check(not EditionContent.validate_registry(EditionContent.SCENE_SLOTS, unmarked).is_empty(),
		"removed Crowe exclusion marker is refused")

	var duplicate: Array = EditionContent.SCENE_SLOTS.duplicate()
	duplicate.append(EditionContent.SCENE_SLOTS[0].duplicate())
	_check(not EditionContent.validate_registry(duplicate, EditionContent.EXCLUDED_PARTNERS).is_empty(),
		"planted duplicate slot id is refused")

	var roster_break: Array = EditionContent.SCENE_SLOTS.duplicate()
	roster_break.append({
		"id": "rook_early", "partner": "captain", "first_build": true,
		"trigger": {"kind": "duel_outcome", "duelist": "captain", "outcome": "defeated"},
		"location": "plaza", "kink_register": "", "cg": "", "dialogue_key": "",
		"status": "empty",
	})
	_check(not EditionContent.validate_registry(roster_break, EditionContent.EXCLUDED_PARTNERS).is_empty(),
		"planted first-build roster break is refused")

	print("EDITION CHECKS RESULT: %d checks, %d failures" % [_checks, _failures])
	get_tree().quit(1 if _failures > 0 else 0)


func _check(condition: bool, label: String) -> void:
	_checks += 1
	if condition:
		print("EDITION CHECKS PASS: ", label)
	else:
		_failures += 1
		printerr("EDITION CHECKS FAIL: ", label)
