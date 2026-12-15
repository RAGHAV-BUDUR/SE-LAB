# Software Engineering Lab implementation guide

This repository is a collection of seven assignments. Labs 1–3 submit design documents. Labs 4–7 include source code, tests, or both. Each lab has its own entry point.

## File structure

```text
SE-LAB/
├── README.md
├── SELAB1.pdf, SELAB2.pdf, SELAB3.pdf
├── SELAB4/
│   ├── BEFORE.mp4, AFTER .mp4, prompt_history.pdf
│   └── 01_frogger-main/01_frogger-main/
│       ├── README.md
│       ├── generate_prompt_history_pdf.py
│       └── frogger/
│           ├── main.py, requirements.txt
│           └── game/
│               ├── __init__.py, collisions.py, frog.py
│               └── game_engine.py, renderer.py, vehicle.py
├── SELAB5/
│   ├── library_system.py, test_library_system.py
│   ├── README.md, issues.md, reflection.md
│   └── reports/lab5/{before,after}/
├── SELAB6/
│   ├── Lab 6/
│   │   ├── water_utility_billing.py, test_water_utility.py
│   │   ├── CodeCoverageTest_01_water_utility.py
│   │   ├── CodeCoverageTest_PES1UG23AM225_water_utility.py
│   │   ├── BranchCoverageTest_01_water_utility.py
│   │   ├── BranchCoverageTest_PES1UG23AM225_water_utility.py
│   │   └── README.md
│   └── reports/lab6/
├── SELAB7/
│   ├── processor.py, test_processor.py
│   ├── FuzzTest_PES1UG23AM225_processor.py
│   ├── README.md
│   └── reports/
└── docs/IMPLEMENTATION.md
```

The [repository index](../README.md) links the design PDFs, handouts, submission sheets, and lab reports. Labs 4–7 also keep report evidence alongside their source. The tree focuses on source and entry points and omits caches and repeated report assets.

## Lab 4 — Frogger game

[`main.py`](../SELAB4/01_frogger-main/01_frogger-main/frogger/main.py) sets up Pygame and runs the frame loop. [`game_engine.py`](../SELAB4/01_frogger-main/01_frogger-main/frogger/game/game_engine.py) owns the current attempt, lives, score, countdown, win and game-over states. Collision or timeout consumes a life. Progress toward the goal earns points and reaching the goal adds a completion bonus.

[`frog.py`](../SELAB4/01_frogger-main/01_frogger-main/frogger/game/frog.py) stores the player's grid position and respawn cell. [`vehicle.py`](../SELAB4/01_frogger-main/01_frogger-main/frogger/game/vehicle.py) moves each obstacle across its lane and wraps it around the screen. [`collisions.py`](../SELAB4/01_frogger-main/01_frogger-main/frogger/game/collisions.py) checks rectangle overlap within a lane, which handles vehicles wider than one grid cell. [`renderer.py`](../SELAB4/01_frogger-main/01_frogger-main/frogger/game/renderer.py) draws the grid, sprites, and game-state banners. The package initializer groups these modules and the [requirements](../SELAB4/01_frogger-main/01_frogger-main/frogger/requirements.txt) list Pygame.

The [prompt history script](../SELAB4/01_frogger-main/01_frogger-main/generate_prompt_history_pdf.py), PDF, and before/after recordings document the lab process.

## Lab 5 — Library loans and static analysis

[`library_system.py`](../SELAB5/library_system.py) manages in-memory loan records, offers add, return and renewal operations, and persists records through JSON load and save helpers. Its fine-rule evaluator uses an abstract syntax tree, or AST, to evaluate its supported arithmetic expressions. [`test_library_system.py`](../SELAB5/test_library_system.py) exercises the loan, fine, and persistence functions.

The [lab README](../SELAB5/README.md), [issues list](../SELAB5/issues.md), and [reflection](../SELAB5/reflection.md) explain the remediation. The [before and after reports](../SELAB5/reports/lab5/) preserve Bandit, Flake8, and Pylint output.

## Lab 6 — Water billing and coverage

[`water_utility_billing.py`](../SELAB6/Lab%206/water_utility_billing.py) contains two functions. `calculate_water_bill()` validates the accounts and fee, skips inactive accounts, applies usage rates and leak waivers, and returns total charges and a status. `check_meter_tampering()` checks each meter's sequence for two consecutive negative changes.

[`test_water_utility.py`](../SELAB6/Lab%206/test_water_utility.py) is the general test suite. The [numbered line tests](../SELAB6/Lab%206/CodeCoverageTest_01_water_utility.py) and [submitted line tests](../SELAB6/Lab%206/CodeCoverageTest_PES1UG23AM225_water_utility.py) exercise statements and billing cases. The [numbered branch tests](../SELAB6/Lab%206/BranchCoverageTest_01_water_utility.py) and [submitted branch tests](../SELAB6/Lab%206/BranchCoverageTest_PES1UG23AM225_water_utility.py) cover decision outcomes such as skipped accounts, tier boundaries, waiver thresholds, and consecutive readings. Coverage outputs live in [the Lab 6 report folder](../SELAB6/reports/lab6/).

## Lab 7 — Meter input and fuzz testing

[`processor.py`](../SELAB7/processor.py) strips selected characters from meter IDs, parses comma-separated integers, and formats colon-separated account records. Its `main()` reads inputs and calls those functions. The code expects strings in the corresponding format. Malformed data that violates those assumptions is the subject of the fuzzing lab.

[`test_processor.py`](../SELAB7/test_processor.py) contains example tests. [`FuzzTest_PES1UG23AM225_processor.py`](../SELAB7/FuzzTest_PES1UG23AM225_processor.py) uses Hypothesis strategies to generate inputs for the processors and includes CLI tests. Use the [Lab 7 README](../SELAB7/README.md) for test entry points and [the analysis report](../SELAB7/reports/fuzz_testing_analysis.md) for documented findings.
