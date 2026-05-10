extends Control

## Training Ground — first vertical-slice location.
##
## Per GDD v2.0.2 §17.2 / §17.3 / §17.6 — the Training Ground is one of the six
## locations. This screen ships ONE activity ("Standard Training") wired to a
## real effects table:
##   -15 Energy   +3 Form   +2 Coach (Stephen Walsh) affinity   advance_slot()
## Energy gate: training is refused below 20 Energy.
##
## Coach dialogue is a 3-line context-aware placeholder until Month 4 ships full
## branching dialogue per §17.8.2.

@onready var name_label: Label = $TopBar/NameLabel
@onready var calendar_label: Label = $TopBar/CalendarLabel
@onready var stats_label: Label = $TopBar/StatsLabel
@onready var dialogue_title: Label = $DialoguePanel/DialogueTitle
@onready var dialogue_label: Label = $DialoguePanel/DialogueLabel
@onready var result_label: Label = $ResultLabel
@onready var standard_button: Button = $StandardTrainingButton
@onready var back_button: Button = $BackButton

func _ready() -> void:
	standard_button.pressed.connect(_on_standard_training_pressed)
	back_button.pressed.connect(_on_back_pressed)
	_refresh_hud()
	# Coach greets the player based on incoming Form so the screen feels alive
	# the moment the player walks in (no need to click anything first).
	dialogue_label.text = GameState.get_coach_line_for_form(GameState.form)
	result_label.text = ""

func _refresh_hud() -> void:
	name_label.text = "%s  (AM, age %d)" % [GameState.player_name, GameState.player_age]
	calendar_label.text = "%s — %s" % [GameState.get_calendar_label(), GameState.current_phase]
	stats_label.text = "Energy %d   Mood %d   Form %d   OVR %.1f   €%d" % [
		GameState.energy, GameState.mood, GameState.form, GameState.ovr, GameState.money,
	]
	var coach_aff: int = int(GameState.npc_affinity.get("stephen_walsh", 0))
	dialogue_title.text = "Coach Stephen Walsh  —  affinity %d / 100" % coach_aff

func _on_standard_training_pressed() -> void:
	var result: Dictionary = GameState.apply_standard_training()
	if result.get("refused", false):
		# Below the Energy gate — Coach refuses to run the session.
		dialogue_label.text = GameState.get_coach_refusal_line()
		result_label.text = "Refused: Energy %d < %d. Try Home (sleep) first." % [
			result["energy_before"], result["energy_gate"],
		]
		return
	# Successful session — update HUD, then show deltas + a Form-based line.
	_refresh_hud()
	dialogue_label.text = GameState.get_coach_line_for_form(GameState.form)
	result_label.text = (
		"Session complete (slot advanced):\n"
		+ "  EN %+d   FORM %+d   COACH %+d" % [
			result["energy_delta"], result["form_delta"], result["coach_affinity_delta"],
		]
	)

func _on_back_pressed() -> void:
	get_tree().change_scene_to_file("res://scenes/week_view.tscn")
