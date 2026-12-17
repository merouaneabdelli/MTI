"""Turns the result of GameBoard.update() into named events, without changing it."""
import aspectlib


class GameEvents:
    """Join points: empty methods that the other aspects are woven into."""

    def monster_hit(self, model, monster):
        pass

    def monster_defeated(self, model, monster):
        pass

    def reward_collected(self, model, points):
        pass

    def game_over(self, model, status):
        pass


events = GameEvents()


@aspectlib.Aspect
def detect_events(model):
    monsters = list(model.monsters)
    score, status, player2 = model.score, model.status, model.player2

    result = yield aspectlib.Proceed

    for monster in monsters:
        if monster in model.monsters:
            continue
        # The other ways a monster disappears: touching a player or leaving the screen
        touched = monster.collides_with(model.player) or (
            player2 is not None and monster.collides_with(player2))
        if not touched and monster.y <= model.height:
            events.monster_hit(model, monster)
            events.monster_defeated(model, monster)  # one hit kills in this game
    if model.score > score:
        events.reward_collected(model, model.score - score)
    if model.status != status:
        events.game_over(model, model.status)

    yield aspectlib.Return(result)
