
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Track player lives, score, level, active state, and persistent high score.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 12, 2026
"""

import json
from pathlib import Path


class GameStats:
    """Track the player's score, lives, level, and game state."""

    def __init__(self, game) -> None:
        """Initialize gameplay statistics and load the saved high score."""
        self.game = game
        self.settings = game.settings

        self.high_score = self._load_high_score()
        self.reset_stats()

    def _load_high_score(self) -> int:
        """Load the saved high score, returning zero if no valid score exists."""
        scores_file = self.settings.scores_file

        try:
            if scores_file.exists():
                with scores_file.open("r", encoding="utf-8") as file:
                    saved_data = json.load(file)

                high_score = saved_data.get("high_score", 0)

                if isinstance(high_score, int) and high_score >= 0:
                    return high_score

        except (OSError, json.JSONDecodeError, AttributeError, TypeError):
            print("Warning: Could not load the saved high score.")

        return 0

    def _save_high_score(self) -> None:
        """Save the current high score to the local JSON file."""
        scores_file = self.settings.scores_file

        try:
            scores_file.parent.mkdir(parents=True, exist_ok=True)

            with scores_file.open("w", encoding="utf-8") as file:
                json.dump(
                    {"high_score": self.high_score},
                    file,
                    indent=4,
                )

        except OSError as error:
            print(f"Warning: Could not save the high score: {error}")

    def reset_stats(self) -> None:
        """Reset the current game while preserving the saved high score."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
        self.game_active = True

    def lose_ship(self) -> bool:
        """Remove one player life and report whether gameplay can continue."""
        if self.ships_left > 0:
            self.ships_left -= 1

        if self.ships_left <= 0:
            self.game_active = False
            return False

        return True

    def increase_score(self, points: int) -> None:
        """Add points and save a new high score when the player sets a record."""
        if points <= 0:
            return

        self.score += points

        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score()

    def advance_level(self) -> None:
        """Advance the level and increase the game's difficulty."""
        self.level += 1
        self.settings.increase_speed()
