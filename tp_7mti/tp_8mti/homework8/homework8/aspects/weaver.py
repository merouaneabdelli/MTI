"""Connects every aspect to the game. Call weave_all() before creating the objects."""
import aspectlib

from aspects import logging_aspect as log
from aspects import monitoring_aspect as monitoring
from aspects import performance_aspect as performance
from aspects.events import GameEvents, detect_events
from controller.game_controller import GameController
from model.game_board import GameBoard
from view.game_view import GameView


def weave_all(log_path="game.log"):
    log.setup_logger(log_path)

    # One weave per method (aspectlib cannot safely weave the same method twice).
    # In each list the first aspect is the inner one, so timing measures only the original code.
    aspectlib.weave("model.game_board.load_level", [
        performance.timed("load_level"),
        log.log_call(lambda path: f"Level file loaded: {path}")])
    aspectlib.weave(GameBoard.update, [performance.timed("update"), detect_events])
    aspectlib.weave(GameBoard.player_shoot, [
        performance.timed("player_shoot"),
        log.log_call(lambda model: "Player 1 shot")])
    aspectlib.weave(GameBoard.player2_shoot, log.log_call(lambda model: "Player 2 shot (if active)"))
    aspectlib.weave(GameView.render, performance.timed("render"))
    aspectlib.weave(GameController.run, log.log_start)

    aspectlib.weave(GameEvents.monster_hit, log.log_call(
        lambda ev, model, m: f"Monster hit: {m.monster_type}"))
    aspectlib.weave(GameEvents.monster_defeated, [
        monitoring.on_monster_defeated,
        log.log_call(lambda ev, model, m: f"Monster defeated: {m.monster_type}")])
    aspectlib.weave(GameEvents.reward_collected, log.log_call(
        lambda ev, model, points: f"Reward: +{points} (score {model.score})"))
    aspectlib.weave(GameEvents.game_over, log.log_call(
        lambda ev, model, status: f"Game ended: {status}"))
