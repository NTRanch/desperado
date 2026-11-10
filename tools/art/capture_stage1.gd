extends SceneTree
## Stage-1 capture driver: runs the real level windowed (under
## Xvfb), walks the heir right, fires once, shifts once, and
## saves viewport captures for the verdict pack. Not a gate.
##
## Run: xvfb-run -a godot --path . --script res://tools/art/capture_stage1.gd

const LEVEL_SCENE: String = "res://scenes/scroller/level.tscn"
const INPUT_SETUP_SCRIPT: String = "res://scripts/input_setup.gd"
const OUT_DIR: String = "/tmp/desp-capture"

var _frames: int = 0


func _initialize() -> void:
	if not InputMap.has_action("shoot"):
		var setup: Node = (load(INPUT_SETUP_SCRIPT) as GDScript).new()
		setup.call("register_actions")
		setup.free()
	DirAccess.make_dir_absolute(OUT_DIR)
	var packed: PackedScene = load(LEVEL_SCENE)
	root.add_child(packed.instantiate())


func _process(_delta: float) -> bool:
	_frames += 1
	if _frames == 30:
		Input.action_press("move_right")
	if _frames == 110:
		Input.action_release("move_right")
		_capture("walk_stop")
	if _frames == 130:
		Input.action_press("shoot")
	if _frames == 150:
		_capture("fire")
		Input.action_release("shoot")
	if _frames == 170:
		Input.action_press("dodge")
	if _frames == 175:
		Input.action_release("dodge")
	if _frames == 185:
		_capture("dodge")
		quit(0)
		return true
	return false


func _capture(label: String) -> void:
	var img: Image = root.get_texture().get_image()
	img.save_png(OUT_DIR + "/" + label + ".png")
	print("captured ", label, " ", img.get_size())
