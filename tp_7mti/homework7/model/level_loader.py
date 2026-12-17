"""Homework 7 (Reflection): build levels and their objects from JSON files."""
import importlib
import json
import os
import re

from model.entities import Monster
from model.homework5_patterns import GameLevel

LEVELS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "levels")


def resolve_monster_class(name: str) -> type:
    """'Zombie' or 'plugins.ghost.Ghost' -> the class object."""
    module_name, _, class_name = name.rpartition(".")
    module_name = module_name or "model.entities"
    if module_name.split(".")[0] not in ("model", "plugins"):
        raise ValueError(f"Module not allowed: {module_name}")
    module = importlib.import_module(module_name)
    cls = getattr(module, class_name, None)
    if not (isinstance(cls, type) and issubclass(cls, Monster)):
        raise ValueError(f"'{name}' is not a Monster class")
    return cls


def create_object(name: str, x: float, y: float, **attributes):
    obj = resolve_monster_class(name)(x, y)
    for key, value in attributes.items():
        if not hasattr(obj, key):
            raise ValueError(f"{name} has no attribute '{key}'")
        setattr(obj, key, value)
    return obj


def find_level_files() -> list[str]:
    """All levels/level<N>.json files, ordered by N."""
    found = []
    for filename in os.listdir(LEVELS_DIR):
        match = re.fullmatch(r"level(\d+)\.json", filename)
        if match:
            found.append((int(match.group(1)), os.path.join(LEVELS_DIR, filename)))
    return [path for _, path in sorted(found)]


def load_level(path: str) -> GameLevel:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    level = GameLevel(
        name=data["name"],
        spawn_interval=data["spawn_interval"],
        monster_types=data["monster_types"],
        target_score=data["target_score"],
    )
    level.world = data.get("world", "theme_default")
    level.objects = data.get("objects", [])
    # Check every class name now, so a typo is reported when the level loads
    for name in level.monster_types + [item["class"] for item in level.objects]:
        resolve_monster_class(name)
    return level
