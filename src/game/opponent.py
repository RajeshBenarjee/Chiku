"""Task B3 (Teammate): Computer opponent decision policies."""

import random
from typing import Sequence

from src.game.types import MatchState, Role


class RandomOpponent:
    """Uniform random AI opponent for v1 Hand Cricket."""

    def __init__(self, valid_moves: Sequence[int] = (1, 2, 3, 4, 5, 6), rng: random.Random | None = None) -> None:
        self.valid_moves = tuple(valid_moves)
        self.rng = rng or random.Random()

    def choose_move(self, state: MatchState | None = None) -> int:
        """Return a random valid move (1-6) for the computer.

        TODO (Task B3):
        - Use self.rng.choice(self.valid_moves) and return it as int.
        """
        raise NotImplementedError("Task B3: implement RandomOpponent.choose_move()")

    def choose_toss_role(self) -> Role:
        """Randomly pick Role.BAT or Role.BOWL when the computer wins the toss.

        TODO (Task B3):
        - Use self.rng.choice([Role.BAT, Role.BOWL]) and return it.
        """
        raise NotImplementedError("Task B3: implement RandomOpponent.choose_toss_role()")
