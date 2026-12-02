"""Shared enums and dataclasses for the Hand Cricket game engine and UI."""

from dataclasses import dataclass, field
from enum import Enum, auto


class GamePhase(Enum):
    """States of the non-blocking Hand Cricket match state machine."""

    TOSS_CALL = auto()
    TOSS_FLIP = auto()
    TOSS_DECISION = auto()
    AI_TOSS_DECISION = auto()
    INNINGS_READY = auto()
    BALL_COUNTDOWN = auto()
    NO_HAND_RETRY = auto()
    BALL_RESULT = auto()
    INNINGS_BREAK = auto()
    MATCH_OVER = auto()


class CoinSide(Enum):
    """Coin flip choices."""

    HEADS = "HEADS"
    TAILS = "TAILS"


class Role(Enum):
    """Player or AI role during an innings."""

    BAT = "BAT"
    BOWL = "BOWL"


class Participant(Enum):
    """Match participants."""

    PLAYER = "YOU"
    COMPUTER = "COMPUTER"


@dataclass
class BallEvent:
    """Outcome of a single delivered ball."""

    innings: int
    ball_number: int
    batter: Participant
    player_move: int
    computer_move: int
    runs_scored: int
    is_wicket: bool
    confidence: float


@dataclass
class MatchState:
    """Full snapshot of the current Hand Cricket match."""

    phase: GamePhase
    phase_started_at: float
    player_toss_call: CoinSide | None = None
    coin_result: CoinSide | None = None
    toss_winner: Participant | None = None
    player_role: Role | None = None
    innings: int = 1
    innings1_score: int = 0
    innings1_balls: int = 0
    innings2_score: int = 0
    innings2_balls: int = 0
    target: int | None = None
    first_batter: Participant | None = None
    ball_history: list[BallEvent] = field(default_factory=list)
    last_event: BallEvent | None = None
    winner: Participant | None = None
    is_tie: bool = False
    result_text: str = ""
    high_score: int = 0
