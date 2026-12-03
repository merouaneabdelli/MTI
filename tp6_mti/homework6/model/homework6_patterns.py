"""Homework 6 design patterns: Strategy, Observer, and Adapter."""
from abc import ABC, abstractmethod
import math
from model.entities import Bullet, Monster



class ShootingStrategy(ABC):
    name: str = "Base"

    @abstractmethod
    def shoot(self, shooter) -> list[Bullet]:
        pass


class SingleShotStrategy(ShootingStrategy):
    name = "Single"

    def shoot(self, shooter) -> list[Bullet]:
        bx = shooter.x + shooter.width / 2 - 4
        by = shooter.y - 15
        return [Bullet(bx, by, vx=0.0, vy=-9.0)]


class SpreadShotStrategy(ShootingStrategy):
    """Fires 3 bullets in a fan/burst pattern."""
    name = "Spread"

    def shoot(self, shooter) -> list[Bullet]:
        bx = shooter.x + shooter.width / 2 - 4
        by = shooter.y - 15
        return [
            Bullet(bx, by, vx=-2.5, vy=-8.6),
            Bullet(bx, by, vx=0.0, vy=-9.0),
            Bullet(bx, by, vx=2.5, vy=-8.6),
        ]


class CircularShotStrategy(ShootingStrategy):
    """Fires 8 bullets in a 360-degree circle around the shooter."""
    name = "Circular"

    def shoot(self, shooter) -> list[Bullet]:
        cx = shooter.x + shooter.width / 2 - 4
        cy = shooter.y + shooter.height / 2 - 8
        bullets = []
        speed = 8.0
        for i in range(8):
            angle = (2 * math.pi / 8) * i
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            bullets.append(Bullet(cx, cy, vx=vx, vy=vy))
        return bullets



class ShootingObserver(ABC):
    @abstractmethod
    def on_shoot(self, event_data: dict) -> None:
        pass


class ShootingSubject:
    def __init__(self):
        self._observers: list[ShootingObserver] = []

    def attach(self, observer: ShootingObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: ShootingObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify_shoot(self, event_data: dict) -> None:
        for observer in self._observers:
            observer.on_shoot(event_data)


class AmmoTrackerObserver(ShootingObserver):
    """Tracks total shots fired and bullets spawned for the HUD panel."""
    def __init__(self):
        self.shots_fired = 0
        self.bullets_fired = 0
        self.last_shooter = "None"
        self.last_mode = "Single"

    def reset(self):
        self.shots_fired = 0
        self.bullets_fired = 0
        self.last_shooter = "None"

    def on_shoot(self, event_data: dict) -> None:
        self.shots_fired += 1
        self.bullets_fired += event_data.get("bullet_count", 1)
        self.last_shooter = event_data.get("shooter", "Player 1")
        self.last_mode = event_data.get("strategy", "Single")


class SoundEventObserver(ShootingObserver):
    """Queues audio trigger events on the model when a shot occurs."""
    def __init__(self, model):
        self.model = model

    def on_shoot(self, event_data: dict) -> None:
        if "shoot" not in self.model.events:
            self.model.events.append("shoot")


class InfoLogObserver(ShootingObserver):
    """Maintains a recent event status message for the HUD."""
    def __init__(self):
        self.last_message = "Ready"

    def reset(self):
        self.last_message = "Ready"

    def on_shoot(self, event_data: dict) -> None:
        shooter = event_data.get("shooter", "Player 1")
        strategy = event_data.get("strategy", "Single")
        count = event_data.get("bullet_count", 1)
        self.last_message = f"{shooter} fired ({strategy}: {count})"


class MonsterPlayerAdapter:
    """
    Wraps an existing Monster instance (without modifying Monster) so it
    exposes the same interface as Player (move_left, move_right, move_up,
    move_down, shoot, health, collides_with, x, y, width, height).
    """
    def __init__(self, monster: Monster, shooting_strategy: ShootingStrategy | None = None):
        self.monster = monster
        self.health = 100
        self.shooting_strategy = shooting_strategy or SingleShotStrategy()
        self.monster.speed = max(self.monster.speed, 5.0)

    @property
    def x(self) -> float:
        return self.monster.x

    @x.setter
    def x(self, value: float) -> None:
        self.monster.x = value

    @property
    def y(self) -> float:
        return self.monster.y

    @y.setter
    def y(self, value: float) -> None:
        self.monster.y = value

    @property
    def width(self) -> int:
        return self.monster.width

    @property
    def height(self) -> int:
        return self.monster.height

    @property
    def monster_type(self) -> str:
        return getattr(self.monster, "monster_type", "monster")

    def set_shooting_strategy(self, strategy: ShootingStrategy) -> None:
        self.shooting_strategy = strategy

    def move_left(self) -> None:
        self.monster.x = max(0, self.monster.x - self.monster.speed)

    def move_right(self, board_width: int) -> None:
        self.monster.x = min(board_width - self.monster.width, self.monster.x + self.monster.speed)

    def move_up(self, min_y: float = 0) -> None:
        self.monster.y = max(min_y, self.monster.y - self.monster.speed)

    def move_down(self, board_height: int) -> None:
        self.monster.y = min(board_height - self.monster.height, self.monster.y + self.monster.speed)

    def shoot(self) -> list[Bullet]:
        return self.shooting_strategy.shoot(self)

    def collides_with(self, other) -> bool:
        return self.monster.collides_with(other)
