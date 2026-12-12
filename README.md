# Alien Invasion — Track 1: Custom Game Mechanics

**Author:** Abdullah Rashid  
**Language:** Python 3.12  
**Game Framework:** Pygame 2.6.1  
**Development Environment:** Visual Studio Code  
**Submission Branch:** `track_1_mechanics`

---

## 1. Project Overview

Alien Invasion is a Python-based 2D space shooter developed using Pygame. The project extends the instructor-provided starter code with custom gameplay mechanics, including player movement, projectile firing, enemy attacks, alien fleet movement, collision detection, scoring, level progression, and game-state management.

The project follows a milestone-based development approach. Each milestone introduces additional gameplay functionality while maintaining a modular, object-oriented project structure.

## 2. Milestone 1 — Core Gameplay Mechanics

Milestone 1 established the initial gameplay prototype, focusing on player controls and targeted enemy return fire.

### Implemented Features

- Player spaceship movement using the left and right arrow keys.
- Player laser firing using the Spacebar.
- Configurable player projectile speed and projectile limits.
- Enemy projectiles aimed toward the player's position when fired.
- Configurable enemy firing intervals and projectile limits.
- Collision detection between enemy projectiles and the player.
- Player life reduction and collision response.
- Ship repositioning after being hit.
- Laser and impact sound effects.

### Milestone 1 Demonstration

**YouTube Unlisted Video:** [https://www.youtube.com/watch?v=Q1RiC6YJII4]

## 3. Milestone 2 — Alien Fleet and Collision Mechanics

Milestone 2 extends the prototype by integrating the alien fleet and additional gameplay interactions.

### Implemented Features

- Creation and management of multiple alien sprites.
- Five-alien V-shaped formation.
- Coordinated horizontal alien fleet movement.
- Fleet direction reversal when aliens reach screen boundaries.
- Downward fleet movement after reaching a horizontal boundary.
- Player projectile interaction with aliens.
- Collision detection involving aliens and the player.
- Alien invasion detection when the fleet reaches the bottom of the screen.
- Player-life management.
- Continued support for player and enemy projectile mechanics.

### Main Components

| File | Responsibility |
|---|---|
| `alien.py` | Defines individual alien behavior and properties. |
| `alien_fleet.py` | Creates and manages the alien fleet and its movement. |
| `game_stats.py` | Manages game statistics, player lives, score, and level. |
| `enemy_arsenal.py` | Controls enemy projectile creation and management. |
| `enemy_bullet.py` | Defines enemy projectile movement and behavior. |
| `alien_invasion.py` | Coordinates the main game loop, events, and gameplay systems. |
| `ship.py` | Manages player spaceship behavior and movement. |
| `arsenal.py` | Manages player projectile creation and updates. |
| `bullet.py` | Defines player projectile behavior. |

### Milestone 2 Demonstration

**YouTube Unlisted Video:** https://youtu.be/y4FM_d3qFH4

## 4. Final Submission — Complete Game and Interface

The final submission integrates the gameplay mechanics from the previous milestones with a game-state and interface system.

### Game States and Interface

- Initial inactive game state with a centered Play button.
- Mouse interaction to start the game.
- Active gameplay state.
- Game Over message when all player lives are lost.
- Play Again button to restart the game.
- Reset functionality for a new game.

### Scoring and Level Progression

- Players receive points for destroying aliens.
- The score is displayed through the heads-up display (HUD).
- A level indicator displays the current level.
- A new alien fleet is created after the current fleet is destroyed.
- Alien movement and projectile speeds increase as the player progresses through levels.
- Enemy firing intervals become shorter as difficulty increases.

### Player and Enemy Mechanics

- Player movement and projectile firing.
- Targeted enemy return fire using an individual extracted projectile image.
- Collision detection between player projectiles and aliens.
- Collision detection between enemy projectiles and the player.
- Player lives decrease after collisions.
- Ship repositioning and projectile clearing after a hit.

### Heads-Up Display

- Current score.
- Remaining player lives represented by ship icons.
- Current game level.

### Final Project Demonstration

**YouTube Unlisted Video:** [Insert Final Project Demo URL after recording]

## 5. Technologies and Dependencies

The project uses:

- Python 3.12
- Pygame 2.6.1
- Visual Studio Code
- Git
- GitHub

The required Python dependencies are listed in `requirements.txt`.

## 6. Project Structure

```text
Alien-Invasion-Project/
│
├── Assets/
│   ├── Fonts/
│   ├── file/
│   ├── images/
│   │   └── enemy_beam_red.png
│   └── sound/
│
├── alien.py
├── alien_fleet.py
├── alien_invasion.py
├── arsenal.py
├── bullet.py
├── button.py
├── enemy_arsenal.py
├── enemy_bullet.py
├── game_stats.py
├── hud.py
├── settings.py
├── ship.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 7. Installation and Setup

### Prerequisites

Install the following software:

1. Python 3.12
2. Git for Windows
3. Visual Studio Code
4. Microsoft Python extension for Visual Studio Code

### Clone the Repository

Open PowerShell or the VS Code terminal and run:

```powershell
git clone https://github.com/arashid7868/Alien-Invasion-Project.git
```

Navigate into the project directory:

```powershell
cd Alien-Invasion-Project
```

Switch to the project development branch:

```powershell
git checkout track_1_mechanics
```

### Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install the project requirements:

```powershell
python -m pip install -r requirements.txt
```

Verify the Pygame installation:

```powershell
python -c "import pygame; print(pygame.version.ver)"
```

## 8. Running the Game

Make sure the virtual environment is activated and the terminal is located in the project root directory.

Run:

```powershell
python alien_invasion.py
```

The Pygame window opens with the initial Play screen. Click Play to begin the game.

## 9. Game Controls

| Key / Input | Action |
|---|---|
| Left Arrow | Move the player's spaceship left. |
| Right Arrow | Move the player's spaceship right. |
| Spacebar | Fire player projectiles. |
| Left Mouse Click | Select Play or Play Again. |
| Q | Quit the game. |

## 10. Configuration

Gameplay settings are maintained in `settings.py`.

These include:

- Screen width and height.
- Frames per second.
- Player movement speed.
- Player projectile speed and limits.
- Enemy projectile speed and limits.
- Enemy firing intervals.
- Alien dimensions and movement speed.
- Fleet spacing and formation settings.
- Player lives and scoring values.
- HUD and button appearance.
- Difficulty and level progression settings.
- Asset file paths.

The configuration-based approach makes it possible to adjust gameplay without changing the core logic of every class.

## 11. Version Control and Development

The project uses Git for source-code management and GitHub for remote repository hosting.

Development and milestone submissions are maintained on the following branch:

```text
track_1_mechanics
```

Meaningful commits document implementation, corrections, integration, and milestone progress.

**Submission Repository:**

https://github.com/arashid7868/Alien-Invasion-Project

**Development Branch:**

https://github.com/arashid7868/Alien-Invasion-Project/tree/track_1_mechanics

## 12. Development Roadmap

| Stage | Development Focus |
|---|---|
| Milestone 1 | Player movement, projectile firing, and targeted enemy return fire. |
| Milestone 2 | Alien fleet integration, fleet movement, and collision mechanics. |
| Final Submission | Game interface, scoring, level progression, and game-state functionality. |

## 13. Author and Source

**Author:** Abdullah Rashid

**Instructor Starter Repository:**

https://github.com/RedBeard41/alien_Invasion_starter

**Submission Repository:**

https://github.com/arashid7868/Alien-Invasion-Project

---

*This project was developed as part of the Python Pygame Alien Invasion course assignment.*
