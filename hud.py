
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Display the player's score, remaining lives, and current level.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 11, 2026
"""

import pygame


class HUD:
    """Manage and display the game's heads-up display."""

    def __init__(self, game) -> None:
        """Initialize the HUD, font, screen, and player-life image."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.stats = game.stats

        self.padding = self.settings.hud_padding

        self.font = pygame.font.Font(
            str(self.settings.font_file),
            self.settings.hud_font_size,
        )

        self.life_image = pygame.image.load(
            str(self.settings.ship_file)
        ).convert_alpha()

        self.life_image = pygame.transform.scale(
            self.life_image,
            (
                self.settings.ship_w,
                self.settings.ship_h,
            ),
        )

        self.life_rect = self.life_image.get_rect()

    def _draw_score(self) -> None:
        """Render and display the current player score."""
        score_text = f"SCORE: {self.stats.score}"

        score_image = self.font.render(
            score_text,
            True,
            self.settings.text_color,
        )

        score_rect = score_image.get_rect()

        score_rect.top = self.padding
        score_rect.right = self.screen_rect.right - self.padding

        self.screen.blit(
            score_image,
            score_rect,
        )

    def _draw_level(self) -> None:
        """Render and display the current game level."""
        level_text = f"LEVEL: {self.stats.level}"

        level_image = self.font.render(
            level_text,
            True,
            self.settings.text_color,
        )

        level_rect = level_image.get_rect()

        level_rect.top = self.padding + 40
        level_rect.right = self.screen_rect.right - self.padding

        self.screen.blit(
            level_image,
            level_rect,
        )

    def _draw_lives(self) -> None:
        """Display one ship icon for each remaining player life."""
        for life_number in range(self.stats.ships_left):
            life_x = (
                self.padding
                + life_number * (self.life_rect.width + 8)
            )

            life_y = self.padding

            self.screen.blit(
                self.life_image,
                (life_x, life_y),
            )

    def draw(self) -> None:
        """Draw the score, level, and remaining lives on the screen."""
        self._draw_score()
        self._draw_level()
        self._draw_lives()
