"""Task B2 (Teammate): High score persistence backed by highest_score.txt."""

from pathlib import Path


class HighScoreStore:
    """Reads and updates the persistent highest score file safely."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> int:
        """Return the stored high score, or 0 if missing/empty/invalid.

        TODO (Task B2):
        1. If self.path does not exist, return 0.
        2. Read text, strip whitespace. If empty, return 0.
        3. Parse as int; if ValueError occurs or value < 0, return 0.
        """
        raise NotImplementedError("Task B2: implement HighScoreStore.load()")

    def save_if_higher(self, score: int) -> int:
        """Update the file if score exceeds the stored high score.

        Returns the resulting highest score.

        TODO (Task B2):
        1. Call self.load() to get current_best.
        2. If score > current_best:
             - Ensure parent directory exists (self.path.parent.mkdir(parents=True, exist_ok=True))
             - Write str(score) to self.path
             - Return score
        3. Otherwise return current_best.
        """
        raise NotImplementedError("Task B2: implement HighScoreStore.save_if_higher()")
