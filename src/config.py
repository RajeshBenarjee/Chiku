"""Application configuration and tunable constants."""

from dataclasses import dataclass
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class AppConfig:
    """Central configuration shared across vision, game engine, and UI."""

    window_name: str = "Chiku - Hand Cricket"
    canvas_width: int = 1280
    canvas_height: int = 720
    cam_panel_width: int = 760
    camera_index: int = 0

    # Paths
    hand_landmarker_model: Path = ROOT_DIR / "assets" / "hand_landmarker.task"
    gesture_model_path: Path = ROOT_DIR / "models" / "hand_gesture_v1.joblib"
    gesture_meta_path: Path = ROOT_DIR / "models" / "hand_gesture_v1.meta.json"
    dataset_path: Path = ROOT_DIR / "data" / "gestures.csv"
    high_score_path: Path = ROOT_DIR / "highest_score.txt"
    duck_image_path: Path = ROOT_DIR / "assets" / "duck.jpeg"
    century_image_path: Path = ROOT_DIR / "assets" / "century.jpeg"

    # Gesture & model settings (1-6 classic hand cricket)
    valid_moves: tuple[int, ...] = (1, 2, 3, 4, 5, 6)
    min_confidence: float = 0.55
    min_stable_frames: int = 5

    # Non-blocking state durations (seconds)
    toss_flip_sec: float = 1.5
    ai_decision_sec: float = 2.0
    innings_ready_sec: float = 1.5
    round_interval_sec: float = 3.0
    lock_window_sec: float = 1.0
    no_hand_retry_sec: float = 1.2
    ball_result_sec: float = 2.0
    innings_break_sec: float = 3.0
