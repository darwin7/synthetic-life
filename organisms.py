"""Bacteria organisms with movement, eating, reproduction, and death."""

from __future__ import annotations

import math
import random

import config as cfg


class Bacterium:
    """A single bacterium in the simulation."""

    __slots__ = (
        "x", "y", "energy", "speed", "energy_efficiency",
        "reproduction_threshold", "species", "alive",
    )

    def __init__(
        self,
        x: float,
        y: float,
        species: str,
        speed: float,
        energy_efficiency: float,
        reproduction_threshold: float,
        energy: float = cfg.STARTING_ENERGY,
    ):
        self.x = x
        self.y = y
        self.species = species
        self.speed = speed
        self.energy_efficiency = energy_efficiency
        self.reproduction_threshold = reproduction_threshold
        self.energy = energy
        self.alive = True

    # --- behaviour --------------------------------------------------------

    def move_toward(self, tx: float, ty: float) -> None:
        """Move toward target (tx, ty), clamped to world bounds."""
        dx = tx - self.x
        dy = ty - self.y
        dist = math.hypot(dx, dy)
        if dist < 1e-6:
            return
        # normalise then scale by speed
        self.x += (dx / dist) * self.speed
        self.y += (dy / dist) * self.speed
        # clamp
        self.x = max(0.0, min(cfg.WORLD_WIDTH, self.x))
        self.y = max(0.0, min(cfg.WORLD_HEIGHT, self.y))

    def wander(self) -> None:
        """Random walk when no food is visible."""
        angle = random.uniform(0, 2 * math.pi)
        self.x += math.cos(angle) * self.speed
        self.y += math.sin(angle) * self.speed
        self.x = max(0.0, min(cfg.WORLD_WIDTH, self.x))
        self.y = max(0.0, min(cfg.WORLD_HEIGHT, self.y))

    def metabolise(self) -> None:
        """Burn energy each tick.  Faster bacteria burn more."""
        cost = cfg.ENERGY_DRAIN_PER_TICK * (self.speed / self.energy_efficiency)
        self.energy -= cost
        if self.energy <= 0:
            self.alive = False

    def can_eat(self, fx: float, fy: float) -> bool:
        return math.hypot(fx - self.x, fy - self.y) <= cfg.EATING_RADIUS

    def eat(self) -> None:
        self.energy += cfg.FOOD_ENERGY

    def can_reproduce(self) -> bool:
        return self.energy >= self.reproduction_threshold

    def reproduce(self) -> Bacterium:
        """Produce one offspring with slight mutations, splitting energy."""
        child_energy = self.energy * cfg.REPRODUCTION_COST_FRACTION
        self.energy -= child_energy

        def mutate(value: float) -> float:
            return max(0.1, value + random.gauss(0, cfg.MUTATION_RATE))

        return Bacterium(
            x=self.x + random.uniform(-5, 5),
            y=self.y + random.uniform(-5, 5),
            species=self.species,
            speed=mutate(self.speed),
            energy_efficiency=mutate(self.energy_efficiency),
            reproduction_threshold=mutate(self.reproduction_threshold),
            energy=child_energy,
        )
