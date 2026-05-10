extends Node

## Game State Singleton (autoloaded as `GameState`).
##
## Holds player stats, week/season progress, and NPC affinities for the
## current playthrough. Per GDD v2.0.2 §17.7 (5 Stats System) and §17.8 (5 NPCs).
## Persistence (save/load) is added in Month 2 — for now state lives in memory only.

# --- Player identity ---
var player_name: String = ""
var player_position: String = "AM"  # AM = attacking midfielder (the #10)
var player_age: int = 22

# --- Stats (5 scales per GDD §17.7) ---
var energy: int = 100             # 0..100
var mood: int = 75                # 0..100
var form: int = 70                # 0..100
var ovr: float = 67.0             # 0..99 (slow burn 67 -> 73 over a season)
var money: int = 5000             # euros
var hunger: int = 0               # sub-stat of Energy (0=satisfied, 100=starving)

# --- Season progress (per GDD §17.9) ---
var current_week: int = 1         # 1..38
var current_day: int = 1          # 1..7 (1=Mon)
var current_slot: int = 0         # 0=Morning, 1=Day, 2=Evening
var current_phase: String = "Pre-season"

# --- NPC Affinity (single 0..100 per NPC, per GDD §17.8) ---
var npc_affinity: Dictionary = {
	"tom_hartley": 50,        # Friend (RW, age 24)
	"stephen_walsh": 40,      # Coach (age 56)
	"marco_esposito": 30,     # Rival (AM, age 25)
	"lily_adcock": 25,        # Romance (age 23)
	"kev_shaw": 60,           # Agent (age 48)
}

const SLOT_NAMES: PackedStringArray = ["Morning", "Day", "Evening"]
const DAY_NAMES: PackedStringArray = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

func _ready() -> void:
	print("[GameState] initialized — ready for new game.")

func reset_for_new_game(new_player_name: String) -> void:
	player_name = new_player_name
	player_position = "AM"
	player_age = 22
	energy = 100
	mood = 75
	form = 70
	ovr = 67.0
	money = 5000
	hunger = 0
	current_week = 1
	current_day = 1
	current_slot = 0
	current_phase = get_phase_for_week(1)
	npc_affinity = {
		"tom_hartley": 50,
		"stephen_walsh": 40,
		"marco_esposito": 30,
		"lily_adcock": 25,
		"kev_shaw": 60,
	}
	print("[GameState] new game started for player: ", player_name)

## Returns the current season phase for the given week (1..38).
## Per GDD §17.9.2:
##   Pre-season   weeks 1..4
##   Autumn       weeks 5..16
##   Winter break weeks 17..18
##   Spring run-in weeks 19..34
##   End of season weeks 35..38
func get_phase_for_week(week: int) -> String:
	if week <= 4:
		return "Pre-season"
	elif week <= 16:
		return "Autumn"
	elif week <= 18:
		return "Winter break"
	elif week <= 34:
		return "Spring run-in"
	else:
		return "End of season"

## Advances the calendar by one slot. Wraps day/week as needed.
## Used by Week View "Next slot" button while activity logic is stubbed.
func advance_slot() -> void:
	current_slot += 1
	if current_slot > 2:
		current_slot = 0
		current_day += 1
		if current_day > 7:
			current_day = 1
			current_week += 1
			current_phase = get_phase_for_week(current_week)

## Convenience: human-readable "Week 12 / Wed / Evening" string for HUD.
func get_calendar_label() -> String:
	var day_name: String = DAY_NAMES[current_day - 1]
	var slot_name: String = SLOT_NAMES[current_slot]
	return "Week %d / %s / %s" % [current_week, day_name, slot_name]

## Bumps an NPC's affinity by `delta`, clamped to 0..100. Returns the new value.
## Per GDD §17.8 — affinity scale is a single 0..100 per NPC.
func bump_npc_affinity(npc_id: String, delta: int) -> int:
	if not npc_affinity.has(npc_id):
		push_warning("[GameState] unknown NPC id: %s" % npc_id)
		return -1
	var current: int = int(npc_affinity[npc_id])
	var new_value: int = clamp(current + delta, 0, 100)
	npc_affinity[npc_id] = new_value
	return new_value

## Applies one "Standard Training" session: -15 Energy, +3 Form, +2 Coach affinity,
## advance_slot. Returns a Dictionary describing the deltas so the UI can show a
## summary toast. Per GDD §17.6 (effects table) — Standard Training row.
##
## If Energy < ENERGY_GATE the training is refused and an empty result is returned
## with `refused = true` and `reason = "energy"`. Caller should branch on that.
const STANDARD_TRAINING_ENERGY_COST: int = 15
const STANDARD_TRAINING_FORM_GAIN: int = 3
const STANDARD_TRAINING_COACH_AFFINITY: int = 2
const STANDARD_TRAINING_ENERGY_GATE: int = 20

func apply_standard_training() -> Dictionary:
	if energy < STANDARD_TRAINING_ENERGY_GATE:
		return {
			"refused": true,
			"reason": "energy",
			"energy_before": energy,
			"energy_gate": STANDARD_TRAINING_ENERGY_GATE,
		}
	var energy_before: int = energy
	var form_before: int = form
	var coach_before: int = int(npc_affinity.get("stephen_walsh", 0))
	energy = clamp(energy - STANDARD_TRAINING_ENERGY_COST, 0, 100)
	form = clamp(form + STANDARD_TRAINING_FORM_GAIN, 0, 100)
	var coach_after: int = bump_npc_affinity("stephen_walsh", STANDARD_TRAINING_COACH_AFFINITY)
	advance_slot()
	return {
		"refused": false,
		"energy_before": energy_before,
		"energy_after": energy,
		"energy_delta": energy - energy_before,
		"form_before": form_before,
		"form_after": form,
		"form_delta": form - form_before,
		"coach_affinity_before": coach_before,
		"coach_affinity_after": coach_after,
		"coach_affinity_delta": coach_after - coach_before,
	}

## Returns one of three Coach (Stephen Walsh) lines based on player Form.
## Hardcoded English placeholder text for the vertical slice — Month 4 will
## ship localised dialogue with branching reply options (per GDD §17.8.2).
func get_coach_line_for_form(player_form: int) -> String:
	if player_form >= 80:
		return "Walsh: \"Sharp work, Carter. Keep it up — you're earning that #10 shirt.\""
	elif player_form >= 60:
		return "Walsh: \"Decent session. We can build on that.\""
	else:
		return "Walsh: \"You need to focus. The match doesn't wait for excuses.\""

## Refusal line when player tries to train below the Energy gate.
func get_coach_refusal_line() -> String:
	return "Walsh: \"You look knackered. Go get some rest, son — come back fresh.\""
