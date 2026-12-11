
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Track player lives, score, level, and active gameplay state.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 10, 2026
"""


class GameStats:
    """Track the player's score, lives, level, and game state."""

    def __init__(self, game) -> None:
        """Initialize gameplay statistics using the game settings."""
        self.game = game
        self.settings = game.settings
        self.reset_stats()

    def reset_stats(self) -> None:
        """Reset the score, lives, level, and active game state."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
        self.game_active = True

    def lose_ship(self) -> bool:
        """Remove one life and return whether the player can continue."""
        if self.ships_left > 0:
            self.ships_left -= 1

        if self.ships_left <= 0:
            self.game_active = False
            return False

        return True

    def increase_score(self, points: int) -> None:
        """Add points when the player destroys an alien."""
        if points > 0:
            self.score += points

    def advance_level(self) -> None:
        """Advance the level and increase the game's difficulty."""
        self.level += 1
        self.settings.increase_speed()
