# Changelog

## [Unreleased]

## [0.2.2] - 2026-12-25
### Added
- `GrowthManager` (`growth_system.py`) to grow crops every 24 hours from `planted_time`
- Connected `GrowthManager.update_crops` to `TimeManager.pass_hour`
- `get_total_hours(day, hour)` helper in `helpers.General`

### Changed
- Replaced sigmoid `growth_curve` with smootherstep formula and removed `CURVE_CONSTANT`
- Refactored `time_system` from `time` counter to `day`/`hour` and updated simulation clock format to `[Day X | HH:00]`
- Renamed `plant_time` to `growth_time` and added `planted_time` in save files and agriculture system
- Removed unused draft growth methods from `HarvestManager`

## [0.2.1] - 2026-12-01
### Added
- `FertilizeManager` with single-field and all-fields fertilization flow
- Hourly fertilization simulation with progress bar, energy consumption/refund and stock tracking
- `fertilizer_need` values for all crops in `foods.json`, fertilization constants in `config.py`, and `fertilizer` storage in `save_system.json`

### Fixed
- Irrigation `field_menu` return handling in `AgricultureController`
- Unused imports in `agriculture_system.py` and PEP 8 style issues in `FertilizeManager`

## [0.2.0] - 2026-11-09
### Added
- `main.py` entry point with a main menu to start agriculture and eating systems
- Hourly irrigation simulation with progress bar, energy and clean water consumption
- Option to irrigate all fields in a single flow

### Changed
- Refactored `WaterManager`: simplified water need calculation to `amount * water_need` and removed `IRRIGATION_CONSTANT`
- Cleaned up `time_system.py`: removed legacy procedural code and unused imports

## [0.2.0-alpha.2] - 2026-10-28
### Changed
- Code, data files, JSON keys, schemas and in-game texts translated to English (PEP 8 naming)
- Save files have a `save_version` (2). Old Turkish-key saves are no longer compatible
- `save/save_system.json` is now tracked and its current state is committed as it changes

### Fixed
- Planting with an empty food stock no longer traps the player in a prompt
- Harvest crash caused by a missing food field
- Irrigation menu navigation (Select Another Field, Main Menu) and the crash on full fields

## [0.2.0-alpha.1] - 2026-10-24
### Changed
- Rewrote the prototype with an OOP architecture (farming, eating, time)
- Data files and folder names translated to English
- Save data split into a tracked template (`save_example.json`) and a local, untracked `save_system.json`
- Systems no longer start the game when imported

### Notes
- No entry point yet, so this version cannot be run as a game

## [0.1.1] - 2026-10-23
### Added
- Farming system: field view, planting, watering table, harvest flow (work in progress)

## [0.1.0] - 2026-10-22
### Added
- Pre-OOP prototype: time system, survival meters, eating system
- JSON-based game data and save structure