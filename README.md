# Snake Game

A classic Snake game implemented in Python using the curses library. The game runs in the terminal and is controlled with arrow keys.

## How to Play

1. Run the game with Python 3:
   ```
   python3 snake_game.py
   ```

2. Controls:
   - **Arrow Keys**: Change the snake's direction (up, down, left, right)
   - **P**: Pause/Resume the game
   - **R**: Restart the game (when game over)
   - **Q**: Quit the game

3. Objective:
   - Guide the snake to eat the food (`@`)
   - Each food item increases your score by 10 points
   - The snake grows longer with each food item eaten
   - Avoid hitting the walls or the snake's own body

## Requirements

- Python 3.x
- Curses library (usually comes with Python on Unix-like systems)

## Game Features

- Classic Snake gameplay mechanics
- Score tracking
- Collision detection
- Pause/resume functionality
- Visual distinction between snake head and body
- Responsive controls