"""3) Monitor events: update statistics, record defeats and show a message."""
from collections import Counter

import aspectlib
import pygame

defeated = Counter()  # monster type -> number defeated
history = []          # (level name, monster type)


@aspectlib.Aspect
def on_monster_defeated(events, model, monster):
    result = yield aspectlib.Proceed
    if not model.demo_mode:  # the tutorial doesn't count
        defeated[monster.monster_type] += 1
        history.append((model.level_name, monster.monster_type))
        message = f"{monster.monster_type.title()} defeated! Total: {sum(defeated.values())}"
        print(message)
        if pygame.display.get_init():
            pygame.display.set_caption(message)
    yield aspectlib.Return(result)
