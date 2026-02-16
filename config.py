"""Simulation configuration parameters."""

# --- World ---
WORLD_WIDTH = 800
WORLD_HEIGHT = 600

# --- Food ---
FOOD_ENERGY = 30             # energy gained from eating one food

# --- Bacteria defaults ---
BACTERIA_INITIAL_PER_SPECIES = 100
STARTING_ENERGY = 80
ENERGY_DRAIN_PER_TICK = 0.3  # base metabolic cost per tick
EATING_RADIUS = 8            # how close to food to eat it
REPRODUCTION_COST_FRACTION = 0.5  # fraction of energy given to offspring

# --- Mutation ---
MUTATION_RATE = 0.1          # std‑dev of gaussian noise added to traits

# --- Species presets ---
SPECIES = {
    "fast": {
        "color": "#e74c3c",       # red
        "speed": 4.0,
        "energy_efficiency": 0.6, # multiplier on drain (lower = worse)
        "reproduction_threshold": 120,
    },
    "slow": {
        "color": "#2ecc71",       # green
        "speed": 1.5,
        "energy_efficiency": 1.4, # multiplier on drain (lower = better savings)
        "reproduction_threshold": 100,
    },
}

# --- Simulation ---
TICK_LIMIT = 2000            # stop after this many ticks (0 = unlimited)
FPS = 30                     # target frames per second for animation
