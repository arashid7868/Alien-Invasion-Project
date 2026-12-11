
"""
Program Name: Alien Invasion - Targeted Enemy Projectile
Author: Abdullah Rashid
Purpose: Define individual enemy projectiles aimed toward the player's ship.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 10, 2026
"""

import math
from typing import TYPE_CHECKING

import pygame
from pygame.sprite import Sprite

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class EnemyBullet(Sprite):
    """Represent an individual enemy projectile aimed at the player."""

    def __init__(
        self,
        game: "AlienInvasion",
        start_x: float,
        start_y: float,
    ) -> None:
        """Initialize one enemy projectile at its firing position."""
        super().__init__()

        self.screen = game.screen
        self.settings = game.settings

        # Load the individual red projectile image.
        original_image = pygame.image.load(
            self.settings.enemy_bullet_file
        ).convert_alpha()

        original_image = pygame.transform.scale(
            original_image,
            (
                self.settings.enemy_bullet_w,
                self.settings.enemy_bullet_h,
            ),
        )

        # Calculate the direction toward the player's current position.
        target_x = float(game.ship.rect.centerx)
        target_y = float(game.ship.rect.centery)

        difference_x = target_x - start_x
        difference_y = target_y - start_y

        distance = math.hypot(difference_x, difference_y)

        if distance == 0:
            self.velocity_x = 0.0
            self.velocity_y = self.settings.enemy_bullet_speed
        else:
            self.velocity_x = (
                difference_x / distance
                * self.settings.enemy_bullet_speed
            )
            self.velocity_y = (
                difference_y / distance
                * self.settings.enemy_bullet_speed
            )

        # Rotate the beam to match its direction of travel.
        angle = -math.degrees(
            math.atan2(self.velocity_x, self.velocity_y)
        )

        self.image = pygame.transform.rotate(
            original_image,
            angle,
        )

        self.rect = self.image.get_rect()
        self.rect.midtop = (
            round(start_x),
            round(start_y),
        )

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self) -> None:
        """Move the projectile along its calculated trajectory."""
        self.x += self.velocity_x
        self.y += self.velocity_y

        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

    def is_off_screen(self) -> bool:
        """Check whether the projectile has left the game screen."""
        screen_rect = self.screen.get_rect()

        return (
            self.rect.bottom < screen_rect.top
            or self.rect.top > screen_rect.bottom
            or self.rect.right < screen_rect.left
            or self.rect.left > screen_rect.right
        )

    def draw_bullet(self) -> None:
        """Draw the individual enemy projectile."""
        self.screen.blit(self.image, self.rect)
