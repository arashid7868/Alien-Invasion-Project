
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Create and display the Play and Play Again buttons.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 11, 2026
"""

import pygame


class Button:
    """Represent an interactive button in the Alien Invasion game."""

    def __init__(self, game, message: str = "Play") -> None:
        """Initialize the button and prepare its appearance."""
        self.game = game
        self.screen = game.screen
        self.settings = game.settings

        self.rect = pygame.Rect(
            0,
            0,
            self.settings.button_w,
            self.settings.button_h,
        )

        self.rect.center = self.screen.get_rect().center

        self.button_color = self.settings.button_color

        self.font = pygame.font.Font(
            str(self.settings.font_file),
            self.settings.button_font_size,
        )

        self._prep_message(message)

    def _prep_message(self, message: str) -> None:
        """Render the button message and center it within the button."""
        self.message_image = self.font.render(
            message,
            True,
            self.settings.button_text_color,
        )

        self.message_rect = self.message_image.get_rect()
        self.message_rect.center = self.rect.center

    def draw_button(self) -> None:
        """Draw the button background, border, and message."""
        pygame.draw.rect(
            self.screen,
            self.button_color,
            self.rect,
        )

        pygame.draw.rect(
            self.screen,
            self.settings.text_color,
            self.rect,
            2,
        )

        self.screen.blit(
            self.message_image,
            self.message_rect,
        )
