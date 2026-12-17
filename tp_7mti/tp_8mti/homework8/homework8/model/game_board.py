import random
from model.entities import Player
from model.homework5_patterns import MonsterFactory
from model.level_loader import create_object, find_level_files, load_level
from model.homework6_patterns import (
    SingleShotStrategy,
    SpreadShotStrategy,
    CircularShotStrategy,
    ShootingSubject,
    AmmoTrackerObserver,
    SoundEventObserver,
    InfoLogObserver,
    MonsterPlayerAdapter,
)


class GameBoard:
    def __init__(self, width: int = 800, height: int = 600, win_scor: int = 100):
        self.width = width
        self.height = height
        self.factory = MonsterFactory()
        self.level = load_level(find_level_files()[0])
        self.demo_mode = False
        self.message = ""
        self.level_number = 1
        self.win_scor = self.level.target_score

        
        self.shooting_strategies = [
            SingleShotStrategy(),
            SpreadShotStrategy(),
            CircularShotStrategy(),
        ]
        self.strategy_index = 0

        
        self.shooting_subject = ShootingSubject()
        self.ammo_observer = AmmoTrackerObserver()
        self.sound_observer = SoundEventObserver(self)
        self.info_observer = InfoLogObserver()

        self.shooting_subject.attach(self.ammo_observer)
        self.shooting_subject.attach(self.sound_observer)
        self.shooting_subject.attach(self.info_observer)

        
        self.player2: MonsterPlayerAdapter | None = None

        self.reset()

    @property
    def current_strategy(self):
        return self.shooting_strategies[self.strategy_index]

    def reset(self):
        self.strategy_index = 0
        self.player = Player(
            x=self.width // 2 - 25,
            y=self.height - 80,
            shooting_strategy=self.current_strategy,
        )
        self.player2 = None
        self.monsters = [] if self.demo_mode else [
            create_object(item["class"], item["x"], item["y"],
                          **{k: v for k, v in item.items() if k not in ("class", "x", "y")})
            for item in self.level.objects
        ]
        self.bullets = []
        self.score = 0
        self.status = "RUNNING"
        self.spawn_timer = 0
        self.events = []
        self.level_name = self.level.name
        self.ammo_observer.reset()
        self.info_observer.reset()

    def cycle_shooting_strategy(self):
        """Switch between Single, Spread, and Circular shooting strategies."""
        self.strategy_index = (self.strategy_index + 1) % len(self.shooting_strategies)
        strategy = self.current_strategy
        self.player.set_shooting_strategy(strategy)
        if self.player2 is not None:
            self.player2.set_shooting_strategy(strategy)

    def toggle_second_player(self):
        """
        Adapter Pattern: Convert an existing Monster on the board (or create one)
        into a controllable Player 2 without modifying the Monster class.
        """
        if self.status != "RUNNING":
            return
        if self.player2 is None:
            if self.monsters:
                chosen_monster = self.monsters.pop(0)
            else:
                chosen_monster = self.factory.create_monster(
                    "dragon", self.width // 2 + 50, self.height - 80
                )
            self.player2 = MonsterPlayerAdapter(
                chosen_monster, shooting_strategy=self.current_strategy
            )
        else:
            self.player2 = None

    def clone_level(self):
        """Go to the next level file; with no file left, clone the level (Prototype)."""
        files = find_level_files()  # re-read, so newly added files are found
        level_number = self.level_number + 1
        if level_number <= len(files):
            self.level = load_level(files[level_number - 1])
        else:
            self.level = self.level.clone()
            self.level.name = f"Level {level_number}"
            self.level.spawn_interval = max(20, self.level.spawn_interval - 5)
            self.level.target_score += 50
        self.level_number = level_number
        self.win_scor = self.level.target_score
        self.reset()

    def toggle_pause(self):
        if self.status == "RUNNING":
            self.status = "PAUSED"
        elif self.status == "PAUSED":
            self.status = "RUNNING"

    def player_shoot(self):
        if self.status == "RUNNING":
            new_bullets = self.player.shoot()
            self.bullets.extend(new_bullets)
            self.shooting_subject.notify_shoot({
                "shooter": "P1",
                "strategy": self.current_strategy.name,
                "bullet_count": len(new_bullets),
            })

    def player2_shoot(self):
        if self.status == "RUNNING" and self.player2 is not None:
            new_bullets = self.player2.shoot()
            self.bullets.extend(new_bullets)
            self.shooting_subject.notify_shoot({
                "shooter": "P2 (Monster)",
                "strategy": self.current_strategy.name,
                "bullet_count": len(new_bullets),
            })

    def update(self):
        self.events.clear()
        if self.status != "RUNNING":
            return

        self.spawn_timer += 1
        if not self.demo_mode and self.spawn_timer >= self.level.spawn_interval:
            self.spawn_timer = 0
            spawn_x = random.randint(0, self.width - 45)
            monster_type = random.choice(self.level.monster_types)
            self.monsters.append(create_object(monster_type, spawn_x, 0))

        for bullet in self.bullets[:]:
            bullet.update()
            if (
                bullet.y + bullet.height < 0
                or bullet.y > self.height
                or bullet.x + bullet.width < 0
                or bullet.x > self.width
            ):
                self.bullets.remove(bullet)

        for monster in self.monsters[:]:
            monster.update(self.player)
            if monster.collides_with(self.player):
                self.player.health -= 25
                self.monsters.remove(monster)
                self.events.append("hit")
            elif self.player2 is not None and monster.collides_with(self.player2):
                self.player2.health -= 25
                self.monsters.remove(monster)
                self.events.append("hit")
                if self.player2.health <= 0:
                    self.player2 = None
            elif monster.y > self.height:
                self.player.health -= 10
                self.monsters.remove(monster)

        for bullet in self.bullets[:]:
            for monster in self.monsters[:]:
                if bullet.collides_with(monster):
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    if monster in self.monsters:
                        self.monsters.remove(monster)
                    self.score += 10
                    self.events.append("hit")
                    break

        if self.demo_mode:
            return  # no winning or losing during the tutorial

        if self.player.health <= 0:
            self.player.health = 0
            self.status = "GAME_OVER"
        elif self.score >= self.win_scor:
            self.status = "WIN"
