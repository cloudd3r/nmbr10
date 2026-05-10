extends Control

## Week View — the main weekly loop screen. Per GDD §10.3 / §17.4 / §17.10.
##
## Month 1 (Foundation): skeleton only — placeholder buttons for the 6
## locations, a HUD that displays the 5 stats from GameState, and a "Next
## slot" button that advances the calendar by one slot. Activities themselves
## are stubbed to a print line; full activity effects (§17.6 effects table)
## land in Month 2.

@onready var stats_label: Label = $TopBar/StatsLabel
@onready var calendar_label: Label = $TopBar/CalendarLabel
@onready var name_label: Label = $TopBar/NameLabel
@onready var locations_grid: GridContainer = $LocationsGrid
@onready var next_button: Button = $BottomBar/NextSlotButton
@onready var back_button: Button = $BottomBar/BackToMenuButton
@onready var log_label: Label = $LogPanel/LogLabel

const LOCATIONS: Array[Dictionary] = [
	{"id": "home", "name": "Home", "color": Color(0.541, 0.420, 0.337, 1.0)},
	{"id": "training", "name": "Training", "color": Color(0.376, 0.502, 0.349, 1.0)},
	{"id": "stadium", "name": "Stadium", "color": Color(0.776, 0.420, 0.341, 1.0)},
	{"id": "pub", "name": "Pub", "color": Color(0.910, 0.608, 0.353, 1.0)},
	{"id": "promenade", "name": "Promenade", "color": Color(0.659, 0.710, 0.761, 1.0)},
	{"id": "club", "name": "Nightclub", "color": Color(0.910, 0.310, 0.580, 1.0)},
]

var log_history: Array[String] = []

func _ready() -> void:
	next_button.pressed.connect(_on_next_slot_pressed)
	back_button.pressed.connect(_on_back_to_menu_pressed)
	_build_location_buttons()
	_refresh_hud()
	_append_log("Welcome, %s. Pre-season starts now." % GameState.player_name)

func _build_location_buttons() -> void:
	for child in locations_grid.get_children():
		child.queue_free()
	for loc in LOCATIONS:
		var btn := Button.new()
		btn.text = loc["name"]
		btn.custom_minimum_size = Vector2(280, 180)
		btn.add_theme_font_size_override("font_size", 32)
		var style_normal := StyleBoxFlat.new()
		style_normal.bg_color = loc["color"]
		style_normal.corner_radius_top_left = 12
		style_normal.corner_radius_top_right = 12
		style_normal.corner_radius_bottom_left = 12
		style_normal.corner_radius_bottom_right = 12
		btn.add_theme_stylebox_override("normal", style_normal)
		btn.pressed.connect(_on_location_pressed.bind(loc["id"], loc["name"]))
		locations_grid.add_child(btn)

func _on_location_pressed(loc_id: String, loc_name: String) -> void:
	# Training Ground is the first fully-implemented location (vertical slice).
	# Other five locations stay stubbed to a log line until later milestones.
	if loc_id == "training":
		get_tree().change_scene_to_file("res://scenes/training_ground.tscn")
		return
	_append_log("Visited %s (%s) — activities arrive in a later milestone." % [loc_name, loc_id])

func _on_next_slot_pressed() -> void:
	GameState.advance_slot()
	# Stub passive decay so the HUD changes visibly. Real per-activity
	# decay tables ship in Month 2 (§17.6 / §17.7).
	GameState.energy = max(0, GameState.energy - 1)
	GameState.mood = max(0, GameState.mood - 1)
	_refresh_hud()
	_append_log("Time advanced to %s." % GameState.get_calendar_label())

func _on_back_to_menu_pressed() -> void:
	get_tree().change_scene_to_file("res://scenes/main_menu.tscn")

func _refresh_hud() -> void:
	name_label.text = "%s  (AM, age %d)" % [GameState.player_name, GameState.player_age]
	calendar_label.text = "%s — %s" % [GameState.get_calendar_label(), GameState.current_phase]
	stats_label.text = "Energy %d   Mood %d   Form %d   OVR %.1f   €%d" % [
		GameState.energy, GameState.mood, GameState.form, GameState.ovr, GameState.money
	]

func _append_log(line: String) -> void:
	log_history.append(line)
	if log_history.size() > 8:
		log_history = log_history.slice(log_history.size() - 8, log_history.size())
	log_label.text = "\n".join(log_history)
