"""
Main entry point for the web version of Snake Game.
Pygbag requires the main file to be named main.py
"""

# Import and run the snake game
from snake_game import main
import asyncio

if __name__ == '__main__':
    asyncio.run(main())
