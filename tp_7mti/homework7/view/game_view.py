import pygame
from view.resource_manager import ResourceManager


class GameView:
    def __init__(self, model, theme_path: str = "assets/theme_default"):
        if not pygame.get_init():
            pygame.init()
        if pygame.display.get_surface() is None:
            pygame.display.init()

        self.model = model
        self.panel_height = 68
        self.screen = pygame.display.set_mode(
            (self.model.width, self.model.height + self.panel_height)
        )
        pygame.display.set_caption("لعبة OOP - معمارية MVC (Homework 7)")
        self.font = pygame.font.SysFont("Arial", 19, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 15)
        self.theme_path = theme_path
        self.resources = ResourceManager(theme_path)
        self._scaled_bg: pygame.Surface | None = None
        self._refresh_scaled_background()

    def _refresh_scaled_background(self) -> None:
        bg = self.resources.images.get("background")
        if bg is not None:
            target_size = (self.model.width, self.model.height)
            if bg.get_size() != target_size:
                self._scaled_bg = pygame.transform.smoothscale(bg, target_size)
            else:
                self._scaled_bg = bg

    def change_theme(self, new_theme_path: str) -> None:
        self.theme_path = new_theme_path
        self.resources = ResourceManager(new_theme_path)
        self._refresh_scaled_background()

    def render(self) -> None:
        for event in getattr(self.model, "events", []):
            sound = self.resources.sounds.get(event)
            if sound:
                sound.play()

        
        pygame.draw.rect(
            self.screen, (30, 30, 45), (0, 0, self.model.width, self.panel_height)
        )
        strategy_name = getattr(getattr(self.model, "current_strategy", None), "name", "Single")
        p2_status = (
            f"ON ({self.model.player2.health}%)"
            if getattr(self.model, "player2", None) is not None
            else "OFF [2]"
        )
        line1 = (
            f"{self.model.level_name} | Score: {self.model.score} | "
            f"P1 HP: {self.model.player.health}% | P2: {p2_status} | "
            f"Status: {self.model.status}"
        )
        text_surface1 = self.font.render(line1, True, (255, 255, 255))
        self.screen.blit(text_surface1, (15, 8))

        ammo_obs = getattr(self.model, "ammo_observer", None)
        info_obs = getattr(self.model, "info_observer", None)
        shots = ammo_obs.shots_fired if ammo_obs else 0
        bullets_cnt = ammo_obs.bullets_fired if ammo_obs else 0
        last_msg = info_obs.last_message if info_obs else "Ready"

        theme_label = "Retro" if "retro" in self.theme_path else "Default"
        line2 = (
            f"Mode [M]: {strategy_name} | Theme [T]: {theme_label} | "
            f"Shots: {shots} ({bullets_cnt}) | {last_msg}"
        )
        text_surface2 = self.small_font.render(line2, True, (180, 220, 255))
        self.screen.blit(text_surface2, (15, 38))

        offset_y = self.panel_height
        if self._scaled_bg is not None:
            self.screen.blit(self._scaled_bg, (0, offset_y))

        
        p = self.model.player
        self.screen.blit(self.resources.images["player"], (p.x, p.y + offset_y))

         
        p2 = getattr(self.model, "player2", None)
        if p2 is not None:
            p2_sprite = self.resources.images.get(
                p2.monster_type, self.resources.images["monster"]
            )
            self.screen.blit(p2_sprite, (p2.x, p2.y + offset_y))
            pygame.draw.rect(
                self.screen,
                (80, 255, 120),
                (p2.x - 2, p2.y + offset_y - 2, p2.width + 4, p2.height + 4),
                2,
            )

        
        for m in self.model.monsters:
            monster_type = getattr(m, "monster_type", "monster")
            monster_sprite = self.resources.images.get(
                monster_type, self.resources.images["monster"]
            )
            self.screen.blit(monster_sprite, (m.x, m.y + offset_y))

        
        for b in self.model.bullets:
            self.screen.blit(self.resources.images["bullet"], (b.x, b.y + offset_y))

        if self.model.status == "GAME_OVER":
            over_surf = self.font.render(
                "GAME OVER - Press R to Restart", True, (255, 80, 80)
            )
            rect = over_surf.get_rect(
                center=(self.model.width // 2, offset_y + self.model.height // 2)
            )
            self.screen.blit(over_surf, rect)
        elif self.model.status == "WIN":
            win_surf = self.font.render(
                "YOU WIN! - Press N for Next Level or R to Restart", True, (80, 255, 120)
            )
            rect = win_surf.get_rect(
                center=(self.model.width // 2, offset_y + self.model.height // 2)
            )
            self.screen.blit(win_surf, rect)

        if getattr(self.model, "demo_mode", False):
            center_x = self.model.width // 2
            for text, y in ((self.model.message, 40), ("DEMO - press ENTER to skip", 70)):
                surf = self.font.render(text, True, (255, 230, 0), (20, 20, 30))
                self.screen.blit(surf, surf.get_rect(center=(center_x, offset_y + y)))

        pygame.display.flip()
