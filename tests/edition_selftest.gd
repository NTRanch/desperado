extends Node
## Scripted edition-scaffolding playthrough (headless gate) — T2.
##
## Run: godot --headless --audio-driver Dummy res://tests/edition_selftest.tscn
## Modes (user args after --):
##   (default) / --edition-mode=confirm — boot -> age gate ->
##     confirm -> title -> run -> duel loop with placeholder
##     outcomes -> scene slots present (empty) -> gallery locked
##     in NG -> ending persists the record -> NG+ gallery opens.
##   --edition-mode=decline — boot -> age gate -> decline -> the
##     game exits cleanly (this process ends inside the game's
##     decline path; the runner asserts exit 0 + the markers).
##
## Placeholder outcomes, disclosed: duels are resolved by emitting
## the duelist's own defeated / surrendered signals — the exact
## signals game.gd listens to, and the ones duelist.gd emits in
## real combat (the pre-existing selftest proves the real combat
## path end to end). This gate proves the edition carrier wiring:
## outcome recording, slot availability, presentation, gallery,
## and persistence. It proves no balance or content claim.
## Run it with a fresh user dir (the runner sets XDG_DATA_HOME)
## so the age gate and the save start from nothing.

const MAIN_SCENE: String = "res://scenes/main.tscn"

var _game: Node
var _checks: int = 0
var _failures: int = 0


func _ready() -> void:
	var mode: String = "confirm"
	for arg: String in OS.get_cmdline_user_args():
		if arg.begins_with("--edition-mode="):
			mode = arg.trim_prefix("--edition-mode=")
	await get_tree().process_frame
	var packed: PackedScene = load(MAIN_SCENE)
	_game = packed.instantiate()
	add_child(_game)
	await _frames(5)
	if mode == "decline":
		await _decline_mode()
		return
	await _confirm_mode()


func _decline_mode() -> void:
	_check(_game.state == _game.STATE_AGE_GATE, "boots to AGE GATE before title")
	print("EDITION SELFTEST DECLINE: declining the age gate")
	_game.decline_age_gate()
	# The game's decline path quits the process with code 0. If
	# two seconds pass and this process is still alive, the path
	# is broken: say so and exit 1.
	await get_tree().create_timer(2.0).timeout
	printerr("EDITION SELFTEST FAIL: decline did not exit the process")
	get_tree().quit(1)


func _confirm_mode() -> void:
	_check(_game.state == _game.STATE_AGE_GATE, "boots to AGE GATE before title")
	_game.confirm_age_gate()
	await _frames(3)
	_check(_game.state == _game.STATE_TITLE, "confirm lands on TITLE")
	_check(bool(_game._load_save().get("age_attested", false)), "attestation persisted at confirm")

	_game.start_run(false)
	await _run_dialogue()
	_check(_game.state == _game.STATE_EXPLORE, "intro dialogue lands in EXPLORE")

	# Testimony 1, then duel I resolved by the defeated signal.
	await _testimony(0)
	await _begin_duel_from_spot(0)
	_game._current_duelist.defeated.emit(_game._current_duelist)
	await _run_dialogue()
	await _drain_scenes()
	_check(String(_game.duel_outcomes.get("enforcer", "")) == "defeated",
		"duel I outcome recorded: enforcer defeated")
	_check(_game.state == _game.STATE_EXPLORE, "explore after duel I")

	# Duel II: testimony 2 draws Juno; she yields (surrendered).
	await _testimony(1)
	_check(_game.state == _game.STATE_DUEL, "witness duel begins from testimony_2")
	_game._current_duelist.surrendered.emit(_game._current_duelist)
	await _run_dialogue()
	_check(String(_game.duel_outcomes.get("witness", "")) == "yielded",
		"duel II outcome recorded: witness yielded")
	# The post-yield slots present themselves, in registry order.
	_check(_game.state == _game.STATE_SCENE, "scene slot presents after the yield")
	_check(_game._current_scene_slot == "juno_post_yield", "first presented slot is juno_post_yield")
	_game._advance_scene()
	_check(_game._current_scene_slot == "juno_testimony_turn", "second presented slot is juno_testimony_turn")
	_game._advance_scene()
	await _frames(2)
	_check(_game.state == _game.STATE_EXPLORE, "explore after the presented slots")
	_check(_game._scenes_seen.has("juno_post_yield") and _game._scenes_seen.has("juno_testimony_turn"),
		"presented slots recorded as seen")

	# Exploration carrier (F2 garnish): the saloon cache, under
	# Truth, opens the third Juno slot.
	var player: Player = _game._player
	_check(player.shift_form(Content.FORM_TRUTH), "shift to Truth for the cache")
	_teleport(Town.CACHE_POSITIONS["cache_saloon"] + Vector2(10, 6))
	await _frames(2)
	_game._do_interact()
	await _run_dialogue()
	await _drain_scenes()
	_check(_game._scenes_seen.has("juno_cache_secret"), "exploration slot presented after cache_saloon")

	# Gallery is NG+ only: locked during the first run.
	_check(not _game.open_gallery(), "gallery refuses to open during NG")
	_check(_game.state == _game.STATE_EXPLORE, "state unchanged after locked gallery attempt")

	# Finish the night; the record persists.
	_game._finish_with_ending("truth")
	await _frames(2)
	_check(_game.state == _game.STATE_ENDING, "ending state reached")
	var save: Dictionary = _game._load_save()
	_check(bool(save.get("high_noon_unlocked", false)), "NG+ unlock persisted")
	_check(String((save.get("duel_outcomes", {}) as Dictionary).get("witness", "")) == "yielded",
		"duel outcomes persisted")
	_check((save.get("scenes_seen", []) as Array).has("juno_post_yield"), "scenes seen persisted")

	# NG+: back to title, gallery opens, entries carry their state.
	_game._on_restart_requested()
	await _frames(2)
	_check(_game.state == _game.STATE_TITLE, "title after ending")
	_check(_game.open_gallery(), "gallery opens in NG+")
	_check(_game.state == _game.STATE_GALLERY, "gallery state reached")
	var states: Dictionary = {}
	for entry: Dictionary in _game.last_gallery_entries:
		states[String(entry["slot_id"])] = String(entry["state"])
	_check(String(states.get("juno_post_yield", "")) == "seen", "gallery marks the seen slot seen")
	_check(String(states.get("rook_post_duel", "")) == "empty", "gallery marks the unseen slot empty")
	_game.close_gallery()
	_check(_game.state == _game.STATE_TITLE, "gallery closes back to title")

	# The NG+ run itself starts (High Noon path).
	_game.start_run(true)
	await _run_dialogue()
	_check(_game.high_noon and _game.state == _game.STATE_EXPLORE, "NG+ run begins in EXPLORE")

	print("EDITION SELFTEST RESULT: %d checks, %d failures" % [_checks, _failures])
	get_tree().quit(1 if _failures > 0 else 0)


func _check(condition: bool, label: String) -> void:
	_checks += 1
	if condition:
		print("EDITION SELFTEST PASS: ", label)
	else:
		_failures += 1
		printerr("EDITION SELFTEST FAIL: ", label)


func _frames(n: int) -> void:
	for i: int in n:
		await get_tree().physics_frame


func _run_dialogue() -> void:
	var guard: int = 0
	while _game.state == _game.STATE_DIALOGUE and guard < 60:
		_game._advance_dialogue()
		await _frames(2)
		guard += 1


func _drain_scenes() -> void:
	var guard: int = 0
	while _game.state == _game.STATE_SCENE and guard < 12:
		_game._advance_scene()
		await _frames(1)
		guard += 1


func _teleport(pos: Vector2) -> void:
	_game._player.global_position = pos


func _testimony(idx: int) -> void:
	_teleport(_game._town.witness_figure.position + Vector2(20, 0))
	await _frames(2)
	_game._do_interact()
	await _run_dialogue()
	_check(_game._testimony_seen[idx], "testimony_%d seen" % (idx + 1))


func _begin_duel_from_spot(idx: int) -> void:
	_teleport(_game.DUEL_SPOTS[idx] + Vector2(-60, 0))
	await _frames(2)
	_game._do_interact()
	await _run_dialogue()
	_check(_game.state == _game.STATE_DUEL, "duel %d begins" % (idx + 1))
