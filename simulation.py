"""Animated visualisation of the synthetic‑life simulation using matplotlib."""

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

import config as cfg
from environment import Environment


def run() -> None:
    env = Environment()

    # --- history tracking -------------------------------------------------
    history: dict[str, list[int]] = {name: [] for name in cfg.SPECIES}
    history["food"] = []
    ticks: list[int] = []

    # --- figure setup -----------------------------------------------------
    fig, (ax_world, ax_pop) = plt.subplots(
        1, 2, figsize=(14, 6),
        gridspec_kw={"width_ratios": [2, 1]},
    )
    fig.suptitle("Synthetic Life Simulation", fontsize=14, fontweight="bold")

    # world axes
    ax_world.set_xlim(0, cfg.WORLD_WIDTH)
    ax_world.set_ylim(0, cfg.WORLD_HEIGHT)
    ax_world.set_aspect("equal")
    ax_world.set_facecolor("#1a1a2e")
    ax_world.set_title("World")

    # population axes
    ax_pop.set_title("Population over time")
    ax_pop.set_xlabel("Tick")
    ax_pop.set_ylabel("Count")

    # scatter artists for the world view
    food_scatter = ax_world.scatter([], [], s=6, c="#f1c40f", alpha=0.6, label="food")
    species_scatters = {}
    for name, preset in cfg.SPECIES.items():
        species_scatters[name] = ax_world.scatter(
            [], [], s=18, c=preset["color"], label=name, edgecolors="white", linewidths=0.3,
        )
    ax_world.legend(loc="upper left", fontsize=8, framealpha=0.7)

    # line artists for the population chart
    pop_lines = {}
    for name, preset in cfg.SPECIES.items():
        line, = ax_pop.plot([], [], color=preset["color"], label=name)
        pop_lines[name] = line
    food_line, = ax_pop.plot([], [], color="#f1c40f", linestyle="--", label="food", alpha=0.5)
    ax_pop.legend(loc="upper right", fontsize=8, framealpha=0.7)

    tick_text = ax_world.text(
        5, cfg.WORLD_HEIGHT - 10, "", fontsize=9, color="white",
        verticalalignment="top",
    )

    # --- animation callback -----------------------------------------------

    def update(_frame: int):
        env.step()

        # record history
        counts = env.population_counts()
        ticks.append(env.tick)
        for name in cfg.SPECIES:
            history[name].append(counts.get(name, 0))
        history["food"].append(len(env.food))

        # update food scatter
        if env.food:
            fx, fy = zip(*env.food)
            food_scatter.set_offsets(list(zip(fx, fy)))
        else:
            food_scatter.set_offsets(np.empty((0, 2)))

        # update bacteria scatters
        for name, scatter in species_scatters.items():
            members = [(b.x, b.y) for b in env.bacteria if b.species == name]
            if members:
                scatter.set_offsets(members)
            else:
                scatter.set_offsets(np.empty((0, 2)))

        # update population lines
        for name, line in pop_lines.items():
            line.set_data(ticks, history[name])
        food_line.set_data(ticks, history["food"])
        ax_pop.relim()
        ax_pop.autoscale_view()

        # tick counter
        total = sum(counts.values())
        tick_text.set_text(f"tick {env.tick}  |  bacteria {total}  |  food {len(env.food)}")

        if env.is_extinct():
            tick_text.set_text(tick_text.get_text() + "  — ALL EXTINCT")

        if cfg.TICK_LIMIT and env.tick >= cfg.TICK_LIMIT:
            ani.event_source.stop()

    ani = animation.FuncAnimation(
        fig, update,
        interval=1000 // cfg.FPS,
        cache_frame_data=False,
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run()
