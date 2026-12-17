"""Homework 7: run the tutorial scenario stored in a file."""
import json
import os

from model.level_loader import LEVELS_DIR, create_object


class DemoRunner:
    def __init__(self, model, path=os.path.join(LEVELS_DIR, "tutorial.json")):
        self.model = model
        with open(path, encoding="utf-8") as file:
            self.steps = json.load(file)
        # Reflection: each "action" in the file must match a do_<action> method
        for step in self.steps:
            if not callable(getattr(self, f"do_{step['action']}", None)):
                raise ValueError(f"Unknown tutorial action: {step['action']}")
        self.index = 0
        self.frame = 0
        self.active = bool(self.steps)
        model.demo_mode = self.active
        if self.active:
            model.reset()  # start the demo on an empty board

    def update(self):
        if not self.active:
            return
        step = self.steps[self.index]
        getattr(self, f"do_{step['action']}")(step, first=self.frame == 0)
        self.frame += 1
        if self.frame >= step.get("frames", 1):
            self.index += 1
            self.frame = 0
            if self.index >= len(self.steps):
                self.stop()

    def stop(self):
        self.active = False
        self.model.demo_mode = False
        self.model.message = ""
        self.model.reset()

    def do_say(self, step, first):
        self.model.message = step["text"]

    def do_move(self, step, first):
        direction = step["direction"]
        move = getattr(self.model.player, f"move_{direction}")
        limits = {"left": (), "right": (self.model.width,),
                  "up": (0,), "down": (self.model.height,)}
        move(*limits[direction])

    def do_spawn(self, step, first):
        if first:
            self.model.monsters.append(create_object(step["class"], step["x"], step["y"]))

    def do_shoot(self, step, first):
        if first:
            self.model.player_shoot()

    def do_change_mode(self, step, first):
        if first:
            self.model.cycle_shooting_strategy()

    def do_second_player(self, step, first):
        if first:
            self.model.toggle_second_player()
