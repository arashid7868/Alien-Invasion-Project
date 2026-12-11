
"""
Program Name: Alien Invasion - Track 1: Custom Game Mechanics
Author: Abdullah Rashid
Purpose: Run the complete game with interactive game states, scoring,
         player lives, level progression, a HUD, and restart functionality.
Starter Code: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 11, 2026
"""

import sys

import pygame

from alien_fleet import AlienFleet
from arsenal import Arsenal
from button import Button
from enemy_arsenal import EnemyArsenal
from game_stats import GameStats
from hud import HUD
from settings import Settings
from ship import Ship


class AlienInvasion:
    """Manage the complete Alien Invasion game."""

    def __init__(self) -> None:
        """Initialize Pygame, game resources, and the starting game state."""
        pygame.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
        )

        pygame.display.set_caption(
            "Alien Invasion - Track 1: Custom Game Mechanics"
        )

        self.bg = pygame.image.load(
            self.settings.bg_file
        ).convert()

        self.bg = pygame.transform.scale(
            self.bg,
            (self.settings.screen_w, self.settings.screen_h),
        )

        self.running = True
        self.clock = pygame.time.Clock()
        self.space_pressed = False

        pygame.mixer.init()

        self.laser_sound = pygame.mixer.Sound(
            self.settings.laser_sound
        )
        self.laser_sound.set_volume(0.7)

        self.impact_sound = pygame.mixer.Sound(
            self.settings.impact_sound
        )
        self.impact_sound.set_volume(0.7)

        self.stats = GameStats(self)

        self.ship = Ship(
            self,
            Arsenal(self),
        )

        self.alien_fleet = AlienFleet(self)

        self.enemy_arsenal = EnemyArsenal(
            self,
            self.alien_fleet,
        )

        self.hud = HUD(self)

        self.play_button = Button(
            self,
            "Play",
        )

        # The game begins in an inactive state.
        self.stats.game_active = False

    def run_game(self) -> None:
        """Run the main game loop until the player closes the application."""
        while self.running:
            self._check_events()

            if self.stats.game_active:
                self.ship.update()

                self.ship.arsenal.update_arsenal()

                self.alien_fleet.update()

                self.enemy_arsenal.update()

                self._check_collisions()

            self._update_screen()

            self.clock.tick(self.settings.fps)

        pygame.quit()

    def _check_collisions(self) -> None:
        """Check player attacks, enemy attacks, and invasion conditions."""
        if not self.stats.game_active:
            return

        self._check_player_bullet_collisions()

        if not self.stats.game_active:
            return

        if pygame.sprite.spritecollideany(
            self.ship,
            self.enemy_arsenal.projectiles,
        ):
            self._ship_hit()
            return

        if pygame.sprite.spritecollideany(
            self.ship,
            self.alien_fleet.aliens,
        ):
            self._ship_hit()
            return

        if self.alien_fleet.check_bottom():
            self._ship_hit()

    def _check_player_bullet_collisions(self) -> None:
        """Remove destroyed aliens and award points to the player."""
        collisions = pygame.sprite.groupcollide(
            self.ship.arsenal.arsenal,
            self.alien_fleet.aliens,
            True,
            True,
        )

        if collisions:
            destroyed_aliens = sum(
                len(aliens)
                for aliens in collisions.values()
            )

            points = (
                self.settings.alien_points
                * destroyed_aliens
            )

            self.stats.increase_score(points)

        if not self.alien_fleet.aliens:
            self.stats.advance_level()
            self._reset_fleet()

    def _ship_hit(self) -> None:
        """Handle a player collision and update the remaining lives."""
        self.impact_sound.play()

        has_lives = self.stats.lose_ship()

        self.ship.arsenal.arsenal.empty()
        self.enemy_arsenal.empty()

        self.ship.center_ship()
        self.space_pressed = False

        if not has_lives:
            self.stats.game_active = False

            self.play_button._prep_message("Play Again")

            return

        self._reset_fleet()

    def _reset_fleet(self) -> None:
        """Create a fresh alien formation and clear enemy projectiles."""
        self.settings.alien_direction = 1

        self.alien_fleet.create_fleet()

        self.enemy_arsenal.empty()

    def _start_game(self) -> None:
        """Start a new game or restart after a game-over state."""
        self.settings.initialize_dynamic_settings()

        self.stats.reset_stats()

        self.ship.center_ship()

        self.ship.arsenal.arsenal.empty()

        self.enemy_arsenal.empty()

        self.settings.alien_direction = 1

        self.alien_fleet.create_fleet()

        self.space_pressed = False

        self.play_button._prep_message("Play")

        self.stats.game_active = True

    def _update_screen(self) -> None:
        """Draw the background, gameplay objects, HUD, and inactive-state UI."""
        self.screen.blit(
            self.bg,
            (0, 0),
        )

        if self.stats.game_active:
            self.alien_fleet.draw()

            self.ship.arsenal.draw()

            self.enemy_arsenal.draw()

            self.ship.draw()

            self.hud.draw()

        else:
            if self.stats.ships_left <= 0:
                self._draw_game_over_message()

            self.play_button.draw_button()

        pygame.display.flip()

    def _draw_game_over_message(self) -> None:
        """Display a game-over message when the player loses all lives."""
        font = pygame.font.Font(
            str(self.settings.font_file),
            self.settings.hud_font_size,
        )

        message_image = font.render(
            "GAME OVER",
            True,
            self.settings.text_color,
        )

        message_rect = message_image.get_rect()

        message_rect.centerx = self.screen.get_rect().centerx
        message_rect.centery = (
            self.screen.get_rect().centery - 100
        )

        self.screen.blit(
            message_image,
            message_rect,
        )

    def _check_events(self) -> None:
        """Process keyboard, mouse, and window events."""
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self._quit_game()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_mouse_button_down_events(event)

    def _check_mouse_button_down_events(
        self,
        event: pygame.event.Event,
    ) -> None:
        """Start or restart the game when the inactive Play button is clicked."""
        if event.button != 1:
            return

        if not self.stats.game_active:
            mouse_position = event.pos

            button_clicked = self.play_button.rect.collidepoint(
                mouse_position
            )

            if button_clicked:
                self._start_game()

    def _check_keydown_events(
        self,
        event: pygame.event.Event,
    ) -> None:
        """Respond to keyboard presses during active gameplay."""
        if event.key == pygame.K_q:
            self._quit_game()

        if not self.stats.game_active:
            return

        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True

        elif event.key == pygame.K_SPACE:
            if not self.space_pressed:
                self.space_pressed = True

                if self.ship.fire():
                    self.laser_sound.play()

    def _check_keyup_events(
        self,
        event: pygame.event.Event,
    ) -> None:
        """Stop continuous movement and firing when keys are released."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

        elif event.key == pygame.K_SPACE:
            self.space_pressed = False

    @staticmethod
    def _quit_game() -> None:
        """Close Pygame and terminate the application."""
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = AlienInvasion()
    game.run_game()
