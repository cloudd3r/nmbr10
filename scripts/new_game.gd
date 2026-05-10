extends Control

## New Game (character creation) controller. Per GDD §10.2.
##
## Month 1 (Foundation): minimal version — name + start button.
## Future: choose nationality, position (AM is hardcoded for MVP — the title
## "The Number 10" implies attacking midfielder), club preference, etc.

@onready var name_input: LineEdit = $VBox/NameInput
@onready var start_button: Button = $VBox/StartButton
@onready var back_button: Button = $VBox/BackButton

func _ready() -> void:
	start_button.pressed.connect(_on_start_pressed)
	back_button.pressed.connect(_on_back_pressed)
	name_input.text_submitted.connect(_on_name_submitted)
	name_input.grab_focus()

func _on_name_submitted(_text: String) -> void:
	_on_start_pressed()

func _on_start_pressed() -> void:
	var entered_name: String = name_input.text.strip_edges()
	if entered_name.is_empty():
		entered_name = "Player"
	GameState.reset_for_new_game(entered_name)
	get_tree().change_scene_to_file("res://scenes/week_view.tscn")

func _on_back_pressed() -> void:
	get_tree().change_scene_to_file("res://scenes/main_menu.tscn")
