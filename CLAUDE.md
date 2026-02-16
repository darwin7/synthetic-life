# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the Simulation

```bash
python main.py
```

Requires Python 3.10+ with `numpy` and `matplotlib`.

## Architecture

This is a 2D bacteria evolution simulation with real-time matplotlib visualization. Two species ("fast" and "slow") compete for food, reproduce with heritable mutations, and die when energy runs out. Dead bacteria become food.

**Module roles:**
- `config.py` — All tunable parameters (world size, species presets, mutation rate, tick limit, FPS). Imported as `cfg` everywhere.
- `organisms.py` — `Bacterium` class: movement, metabolism, eating, reproduction with Gaussian trait mutation. Uses `__slots__` for performance.
- `environment.py` — `Environment` class: owns the bacteria list and food list, runs the per-tick simulation loop (`step()`), handles nearest-food search and lifecycle (dead bacteria → food).
- `simulation.py` — matplotlib `FuncAnimation` loop: sets up the figure with a world view (scatter plots) and a population-over-time chart, calls `env.step()` each frame.
- `main.py` — Entry point, just calls `simulation.run()`.

**Key simulation loop** (`Environment.step()`): Each tick, every living bacterium finds nearest food, moves toward it (or wanders), metabolises energy, and optionally reproduces. Dead bacteria are converted to food, then removed.

**Metabolism formula:** `cost = ENERGY_DRAIN_PER_TICK * (speed / energy_efficiency)` — faster bacteria pay more energy per tick.
