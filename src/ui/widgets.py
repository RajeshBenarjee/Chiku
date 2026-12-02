"""Task B4 (Teammate): Reusable OpenCV UI widgets and image helpers."""

from dataclasses import dataclass
from typing import Sequence

import cv2
import numpy as np

from src.game.types import BallEvent


@dataclass(frozen=True)
class Button:
    """Clickable rectangular button rendered on the OpenCV canvas."""

    id: str
    label: str
    rect: tuple[int, int, int, int]  # (x1, y1, x2, y2)
    hotkey: str = ""
    enabled: bool = True


def is_point_in_rect(x: int, y: int, rect: tuple[int, int, int, int]) -> bool:
    """Return True if (x, y) lies inside or on the edges of rect (x1, y1, x2, y2).

    TODO (Task B4):
    - Unpack x1, y1, x2, y2 = rect
    - Return x1 <= x <= x2 and y1 <= y <= y2
    """
    raise NotImplementedError("Task B4: implement is_point_in_rect()")


def draw_button(
    canvas: np.ndarray,
    button: Button,
    hovered: bool = False,
) -> None:
    """Draw a styled button with its label and optional hotkey hint onto canvas.

    TODO (Task B4):
    1. Pick fill color based on button.enabled and hovered.
    2. Draw filled rectangle (cv2.rectangle with thickness=-1) and border.
    3. Draw centered label text (plus hotkey like '[H] HEADS' if button.hotkey is set).
    """
    raise NotImplementedError("Task B4: implement draw_button()")


def draw_ball_ticker(
    canvas: np.ndarray,
    events: Sequence[BallEvent],
    origin: tuple[int, int],
    max_items: int = 8,
) -> None:
    """Draw recent ball outcomes as colored circles (green=runs, red='W' for out).

    TODO (Task B4):
    1. Take the last `max_items` events: recent = list(events)[-max_items:]
    2. For each index i, event in enumerate(recent):
       - Compute circle center cx = origin[0] + i * 44, cy = origin[1]
       - Color red if event.is_wicket else green
       - Draw filled circle (radius ~16) and centered text ('W' or str(event.runs_scored))
    """
    raise NotImplementedError("Task B4: implement draw_ball_ticker()")


def fit_overlay_image(image: np.ndarray | None, max_width: int, max_height: int) -> np.ndarray | None:
    """Safely resize an overlay image (e.g. duck.jpeg / century.jpeg) to fit within max bounds.

    TODO (Task B4):
    1. If image is None or empty, return None.
    2. Compute scale = min(max_width / w, max_height / h, 1.0) (or always scale to fit).
    3. Resize with cv2.resize and return the resized BGR array.
    """
    raise NotImplementedError("Task B4: implement fit_overlay_image()")
