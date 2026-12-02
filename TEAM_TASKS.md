# Team Task Split (`feature/opencv-game-v1`)

## Setup After Cloning
```powershell
git clone <repo-url>
cd Hand_Cricket
git switch feature/opencv-game-v1
pip install -r requirements.txt
```

Create your own branch off `feature/opencv-game-v1` before editing:
```powershell
git switch -c teammate/tasks
```

---

## Teammate Tasks (Beginner-Friendly & Independent)

Follow the `TODO` comments inside each file—all function names and types are already wired up!

1. **Task B2 — High Score Storage** (`src/game/storage.py`)
   - Implement `HighScoreStore.load()` and `HighScoreStore.save_if_higher(score)`.
   - Must safely handle empty (`highest_score.txt` is currently 0 bytes), missing, or invalid files.
2. **Task B3 — Random AI Opponent** (`src/game/opponent.py`)
   - Implement `RandomOpponent.choose_move()` (`1–6`) and `RandomOpponent.choose_toss_role()`.
3. **Task B4 — OpenCV UI Helper Widgets** (`src/ui/widgets.py`)
   - Implement `is_point_in_rect()`, `draw_button()`, `draw_ball_ticker()`, and `fit_overlay_image()`.
4. **Task B5 — Run & Expand Unit Tests** (`tests/test_teammate_starter.py`)
   - Run `pytest tests/test_teammate_starter.py` until all tests pass, then add edge-case tests (e.g., invalid text in `highest_score.txt`, `draw_button` smoke test).
5. **Task B1 — Multi-User `1–6` Data Collection** *(once `scripts/collect_data.py` is pushed)*
   - Record ~100–150 samples per gesture (`1–6`) using your own hand in 2 different lighting conditions so our model generalizes across two people!
6. **Task B6 — `README.md`**
   - Document project setup, rules (toss, 3s interval, out on match, role swap, chase target), keyboard/mouse controls, and accurate stack (MediaPipe + Random Forest, `1–6`).
