
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Manage player ship movement, positioning, rendering, and firing.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 11, 2026
"""

from typing import TYPE_CHECKING

import pygame

from arsenal import Arsenal

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Ship:
    """Represent and manage the player's spaceship."""

    def __init__(self, game: "AlienInvasion", arsenal: Arsenal) -> None:
        """Initialize the ship, load its image, and set its starting position."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()

        self.image = pygame.image.load(
            self.settings.ship_file
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (self.settings.ship_w, self.settings.ship_h),
        )

        self.rect = self.image.get_rect()
        self.rect.midbottom = self.boundaries.midbottom

        self.moving_right = False
        self.moving_left = False
        self.x = float(self.rect.x)

        self.arsenal = arsenal

    def update(self) -> None:
        """Update the ship's position based on the current movement input."""
        self._update_ship_movement()

    def _update_ship_movement(self) -> None:
        """Move the ship horizontally without allowing it off the screen."""
        if self.moving_right and self.rect.right < self.boundaries.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > self.boundaries.left:
            self.x -= self.settings.ship_speed

        self.rect.x = round(self.x)

        if self.rect.left < self.boundaries.left:
            self.rect.left = self.boundaries.left
            self.x = float(self.rect.x)

        if self.rect.right > self.boundaries.right:
            self.rect.right = self.boundaries.right
            self.x = float(self.rect.x)

    def center_ship(self) -> None:
        """Position the ship at the bottom-center and stop horizontal movement."""
        self.rect.midbottom = self.boundaries.midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def draw(self) -> None:
        """Render the player's ship on the game screen."""
        self.screen.blit(self.image, self.rect)

    def fire(self) -> bool:
        """Fire a projectile if the arsenal has available capacity."""
        return self.arsenal.fire_bullet()
