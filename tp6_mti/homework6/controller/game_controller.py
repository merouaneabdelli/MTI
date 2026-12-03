import os
import pygame


class GameController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_theme = "default"

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                # Player 1 shoot
                if event.key == pygame.K_SPACE:
                    self.model.player_shoot()
                # Strategy Pattern: switch shooting mode (M)
                elif event.key == pygame.K_m:
                    self.model.cycle_shooting_strategy()
                # Adapter Pattern: toggle Monster as Player 2 (2)
                elif event.key == pygame.K_2:
                    self.model.toggle_second_player()
                # Player 2 shoot (F or Left Ctrl)
                elif event.key in (pygame.K_f, pygame.K_LCTRL):
                    self.model.player2_shoot()
                elif event.key == pygame.K_p:
                    self.model.toggle_pause()
                elif event.key == pygame.K_r and self.model.status in ("GAME_OVER", "WIN"):
                    self.model.reset()
                elif event.key == pygame.K_n and self.model.status == "WIN":
                    self.model.clone_level()
                elif event.key == pygame.K_t:
                    if self.current_theme == "default":
                        self.view.change_theme(os.path.join("assets", "theme_retro"))
                        self.current_theme = "retro"
                    else:
                        self.view.change_theme(os.path.join("assets", "theme_default"))
                        self.current_theme = "default"

        keys = pygame.key.get_pressed()
        if self.model.status == "RUNNING":
            # Player 1 movement (Arrow keys)
            if keys[pygame.K_LEFT]:
                self.model.player.move_left()
            if keys[pygame.K_RIGHT]:
                self.model.player.move_right(self.model.width)
            if keys[pygame.K_UP]:
                self.model.player.move_up(0)
            if keys[pygame.K_DOWN]:
                self.model.player.move_down(self.model.height)

            # Player 2 (Adapted Monster) movement (WASD)
            if self.model.player2 is not None:
                if keys[pygame.K_a]:
                    self.model.player2.move_left()
                if keys[pygame.K_d]:
                    self.model.player2.move_right(self.model.width)
                if keys[pygame.K_w]:
                    self.model.player2.move_up(0)
                if keys[pygame.K_s]:
                    self.model.player2.move_down(self.model.height)

    def run(self):
        while self.running:
            self.handle_input()
            self.model.update()
            self.view.render()
            self.clock.tick(60)
        pygame.quit()
