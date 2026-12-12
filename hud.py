
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Display the player's score, high score, remaining lives, and level.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 12, 2026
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

    def _draw_text(
        self,
        message: str,
        top: int,
        center: bool = False,
        right: bool = False,
    ) -> None:
        """Render text and position it on the game screen."""
        text_image = self.font.render(
            message,
            True,
            self.settings.text_color,
        )

        text_rect = text_image.get_rect()
        text_rect.top = top

        if center:
            text_rect.centerx = self.screen_rect.centerx
        elif right:
            text_rect.right = self.screen_rect.right - self.padding
        else:
            text_rect.left = self.padding

        self.screen.blit(text_image, text_rect)

    def _draw_score(self) -> None:
        """Display the current player score."""
        self._draw_text(
            f"SCORE: {self.stats.score}",
            self.padding,
            right=True,
        )

    def _draw_high_score(self) -> None:
        """Display the highest score achieved on this computer."""
        self._draw_text(
            f"HIGH SCORE: {self.stats.high_score}",
            self.padding,
            center=True,
        )

    def _draw_level(self) -> None:
        """Display the current game level."""
        self._draw_text(
            f"LEVEL: {self.stats.level}",
            self.padding + 40,
            right=True,
        )

    def _draw_lives(self) -> None:
        """Display one ship icon for each remaining player life."""
        for life_number in range(self.stats.ships_left):
            life_x = (
                self.padding
                + life_number * (self.life_rect.width + 8)
            )

            self.screen.blit(
                self.life_image,
                (life_x, self.padding),
            )

    def draw(self) -> None:
        """Draw the current score, high score, level, and remaining lives."""
        self._draw_score()
        self._draw_high_score()
        self._draw_level()
        self._draw_lives()

    def draw_final_scores(self) -> None:
        """Display the final score and saved high score after game over."""
        self._draw_text(
            f"FINAL SCORE: {self.stats.score}",
            self.screen_rect.centery + 35,
            center=True,
        )

        self._draw_text(
            f"HIGH SCORE: {self.stats.high_score}",
            self.screen_rect.centery + 75,
            center=True,
        )
