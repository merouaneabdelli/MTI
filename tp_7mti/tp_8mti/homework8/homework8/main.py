import os
import pygame
from model.game_board import GameBoard
from model.alt_game_model import CatchGameModel
from view.game_view import GameView
from controller.game_controller import GameController
from aspects import performance_aspect
from aspects.weaver import weave_all

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    pygame.init()
    pygame.mixer.init()
    weave_all()  

    model = GameBoard(width=800, height=600)

    view = GameView(model, theme_path=os.path.join("assets", "theme_default"))
    controller = GameController(model, view)
    controller.run()
    print(performance_aspect.report())
