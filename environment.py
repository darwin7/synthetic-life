"""World environment: manages food particles and bacteria lifecycle."""

from __future__ import annotations

import math
import random
from typing import List, Tuple

import config as cfg
from organisms import Bacterium


class Environment:
    """2‑D bounded world with food and bacteria."""

    def __init__(self) -> None:
        self.food: List[Tuple[float, float]] = []
        self.bacteria: List[Bacterium] = []
        self.tick = 0
        self._spawn_initial_bacteria()

    # --- initialisation ---------------------------------------------------

    def _spawn_initial_bacteria(self) -> None:
        for name, preset in cfg.SPECIES.items():
            for _ in range(cfg.BACTERIA_INITIAL_PER_SPECIES):
                b = Bacterium(
                    x=random.uniform(0, cfg.WORLD_WIDTH),
                    y=random.uniform(0, cfg.WORLD_HEIGHT),
                    species=name,
                    speed=preset["speed"],
                    energy_efficiency=preset["energy_efficiency"],
                    reproduction_threshold=preset["reproduction_threshold"],
                )
                self.bacteria.append(b)

    # --- food helpers -----------------------------------------------------

    def _drop_food(self, x: float, y: float) -> None:
        """Drop food at the location where a bacterium died."""
        self.food.append((x, y))

    # --- per‑tick update --------------------------------------------------

    def step(self) -> None:
        """Advance the simulation by one tick."""
        self.tick += 1

        newborns: List[Bacterium] = []

        for b in self.bacteria:
            if not b.alive:
                continue

            # find nearest food
            nearest = self._nearest_food(b)
            if nearest is not None:
                fx, fy = self.food[nearest]
                b.move_toward(fx, fy)
                if b.can_eat(fx, fy):
                    b.eat()
                    self.food.pop(nearest)
            else:
                b.wander()

            b.metabolise()

            if b.alive and b.can_reproduce():
                newborns.append(b.reproduce())

        # dead bacteria become food
        for b in self.bacteria:
            if not b.alive:
                self._drop_food(b.x, b.y)

        self.bacteria = [b for b in self.bacteria if b.alive]
        self.bacteria.extend(newborns)

    def _nearest_food(self, b: Bacterium) -> int | None:
        if not self.food:
            return None
        best_i = None
        best_d = math.inf
        for i, (fx, fy) in enumerate(self.food):
            d = math.hypot(fx - b.x, fy - b.y)
            if d < best_d:
                best_d = d
                best_i = i
        return best_i

    # --- statistics -------------------------------------------------------

    def population_counts(self) -> dict[str, int]:
        counts: dict[str, int] = {name: 0 for name in cfg.SPECIES}
        for b in self.bacteria:
            counts[b.species] = counts.get(b.species, 0) + 1
        return counts

    def is_extinct(self) -> bool:
        return len(self.bacteria) == 0
