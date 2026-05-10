# The Number 10

Solo-dev football life simulator. Top-down pixel art. 1 season MVP.

## Status

- **Version:** v0.1.0 (Month 1 — Foundation)
- **Engine:** [Godot 4.3 stable](https://godotengine.org/download)
- **Platforms:** Steam (Windows + Linux first), Mac post-release
- **Languages:** Russian first, English ASAP after release
- **Source of truth:** GDD v2.0.2 SOLO MVP (Deepened Concept А)

## Quick start

1. Install Godot 4.3 stable from <https://godotengine.org/download>
2. Clone this repo:
   ```bash
   git clone https://github.com/cloudd3r/nmbr10.git
   cd nmbr10
   ```
3. Open Godot, click **Import** and select the `project.godot` file in the repo root.
4. Press **F5** (Run project) to launch the Main Menu.

## Project structure

```
nmbr10/
├── project.godot       # Godot 4.3 project file
├── icon.svg            # Window icon
├── scenes/             # Scene files (.tscn)
│   ├── main_menu.tscn
│   ├── new_game.tscn
│   └── week_view.tscn
├── scripts/            # GDScript controllers (.gd)
│   ├── game_state.gd   # Autoloaded singleton (player stats, season progress, NPC affinity)
│   ├── main_menu.gd
│   ├── new_game.gd
│   └── week_view.gd
├── data/               # Game data (NPCs, activities, events) — populated in Month 2+
├── assets/             # Art, audio, fonts — populated in Month 6
└── addons/             # Godot addons (none yet)
```

## Roadmap (12-month solo-dev MVP per GDD v2.0.2)

- **Month 1 (current):** Foundation — Main Menu + New Game + Week View skeleton
- Month 2: Core weekly loop + 18 activities + 5 stats system
- Month 3: Match system v1 (А+В Hybrid: text feed + 2 stinger PoC)
- Month 4: League simulator + season structure (38 weeks, 5 phases)
- Month 5: Random events + content balance
- Month 6: Art pipeline + first pass + 8 stinger types
- Month 7: Audio + season epilogue
- Month 8: Onboarding + UX polish
- Month 9: Internal beta + bug fixes
- Month 10: Steam integration + page
- Month 11: Beta playtest + fixes
- **Month 12: RELEASE on Steam**

## Design highlights (from GDD v2.0.2 §17)

- **City:** England Midlands T2 (Leicester / Coventry vibe), 6 locations on a single-screen isometric hub
- **Activities:** 18 (3 per location × 6 locations) per week (3 slots × 7 days = 21 slots/week)
- **Stats:** 5 scales — Energy (with Hunger sub), Mood, Form, OVR (67→73 slow burn), Money
- **NPCs:** 5 — Tom Hartley (friend), Stephen Walsh (coach), Marco Esposito (rival), Lily Adcock (romance), Kev Shaw (agent)
- **Season:** 38 weeks, 26 matches (22 league + 4 cup), 5 phases, 4 ritual events
- **Match:** А+В Hybrid — text feed + 3-5 stinger animations per match

## License

Personal solo-dev project. All rights reserved (cloudd3r).
