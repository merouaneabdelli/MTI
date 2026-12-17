"""1) Log game events."""
import logging

import aspectlib

logger = logging.getLogger("game")


def setup_logger(path="game.log"):
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s | %(message)s")
    for handler in (logging.FileHandler(path, mode="w", encoding="utf-8"), logging.StreamHandler()):
        handler.setFormatter(formatter)
        logger.addHandler(handler)


def log_call(describe):
    """Build an aspect that logs describe(*args) after the method has run."""
    @aspectlib.Aspect
    def aspect(*args):
        result = yield aspectlib.Proceed
        model = args[0] if hasattr(args[0], "demo_mode") else (args[1] if len(args) > 1 else None)
        prefix = "[DEMO] " if getattr(model, "demo_mode", False) else ""
        logger.info(prefix + describe(*args))
        yield aspectlib.Return(result)
    return aspect


@aspectlib.Aspect
def log_start(controller):
    logger.info("Game started")
    result = yield aspectlib.Proceed
    logger.info("Game closed")
    yield aspectlib.Return(result)
