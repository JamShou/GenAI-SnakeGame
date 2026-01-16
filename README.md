# Snake Game

A classic Snake game built with Python and Pygame.

## Installation

1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1  # Windows PowerShell
   # or
   venv\Scripts\activate.bat     # Windows Command Prompt
   # or
   source venv/bin/activate     # Mac/Linux
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

```bash
python snake_game.py
```

## Controls

- **Arrow Keys**: Control the snake direction (↑ ↓ ← →)
- **Close window**: Exit the game

## Features

- Classic snake gameplay
- Score tracking (10 points per food)
- Collision detection (resets if snake hits itself)
- Wrapping screen edges
- Smooth movement and rendering
- Background music with volume toggle
- Start screen and game over screen

## Audio

- Background music (`music.mp3`) generated using [Suno](https://www.suno.ai)
- Music is uncopyrighted and free to use

## Game Rules

- Use arrow keys to control the snake
- Eat the red food to grow and increase your score
- Avoid hitting your own tail
- The snake wraps around the screen edges
