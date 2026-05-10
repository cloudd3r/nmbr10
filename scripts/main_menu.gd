extends Control

## Main Menu controller. Per GDD §10.1.
##
## Month 1 (Foundation): only "New Game" and "Quit" are wired up.
## Continue and Settings are present but disabled until Month 2 (save/load)
## and Month 8 (settings polish), respectively.

@onready var new_game_button: Button = $VBox/NewGameButton
@onready var continue_button: Button = $VBox/ContinueButton
@onready var settings_button: Button = $VBox/SettingsButton
@onready var quit_button: Button = $VBox/QuitButton

func _ready() -> void:
	new_game_button.pressed.connect(_on_new_game_pressed)
	continue_button.pressed.connect(_on_continue_pressed)
	settings_button.pressed.connect(_on_settings_pressed)
	quit_button.pressed.connect(_on_quit_pressed)
	# Month 1: nothing to load yet, no settings to tweak.
	continue_button.disabled = true
	settings_button.disabled = true

func _on_new_game_pressed() -> void:
	get_tree().change_scene_to_file("res://scenes/new_game.tscn")

func _on_continue_pressed() -> void:
	# Month 2+: load saved game state and jump to week_view.
	pass

func _on_settings_pressed() -> void:
	# Month 8: open settings overlay.
	pass

func _on_quit_pressed() -> void:
	get_tree().quit()
