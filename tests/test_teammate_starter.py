"""Task B5 (Teammate): Starter unit tests for storage, opponent, and widgets.

Run with:
    pytest tests/test_teammate_starter.py
"""

import random
from pathlib import Path

import numpy as np

from src.game.opponent import RandomOpponent
from src.game.storage import HighScoreStore
from src.game.types import Role
from src.ui.widgets import is_point_in_rect, fit_overlay_image


def test_high_score_empty_or_missing(tmp_path: Path) -> None:
    score_file = tmp_path / "highest_score.txt"
    store = HighScoreStore(score_file)
    assert store.load() == 0

    score_file.write_text("", encoding="utf-8")
    assert store.load() == 0


def test_high_score_updates_only_when_higher(tmp_path: Path) -> None:
    score_file = tmp_path / "highest_score.txt"
    store = HighScoreStore(score_file)

    assert store.save_if_higher(25) == 25
    assert store.load() == 25
    assert store.save_if_higher(10) == 25
    assert store.load() == 25


def test_random_opponent_returns_valid_moves_and_roles() -> None:
    opponent = RandomOpponent(valid_moves=(1, 2, 3, 4, 5, 6), rng=random.Random(42))
    moves = {opponent.choose_move() for _ in range(50)}
    assert moves.issubset({1, 2, 3, 4, 5, 6})
    assert opponent.choose_toss_role() in {Role.BAT, Role.BOWL}


def test_is_point_in_rect() -> None:
    rect = (10, 20, 110, 70)
    assert is_point_in_rect(50, 40, rect) is True
    assert is_point_in_rect(10, 20, rect) is True
    assert is_point_in_rect(9, 40, rect) is False
    assert is_point_in_rect(50, 71, rect) is False


def test_fit_overlay_image_respects_bounds() -> None:
    img = np.zeros((400, 800, 3), dtype=np.uint8)
    resized = fit_overlay_image(img, max_width=180, max_height=180)
    assert resized is not None
    h, w = resized.shape[:2]
    assert w <= 180 and h <= 180
    assert fit_overlay_image(None, 180, 180) is None
