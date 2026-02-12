#!/usr/bin/env python3
"""
Snake Game - Terminal Version

A classic Snake game implemented using Python's curses library.
Use arrow keys to control the snake's direction.
Eat food ('@') to grow and earn points.
Game ends if snake hits walls or itself.
"""

import curses
import random
import time


class SnakeGame:
    def __init__(self):
        self.snake = [(10, 10), (10, 9), (10, 8)]
        self.direction = 'RIGHT'
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.paused = False
        
    def generate_food(self):
        """Generate food at random position not occupied by snake."""
        while True:
            food = (
                random.randint(1, curses.LINES - 2),
                random.randint(1, curses.COLS - 2)
            )
            if food not in self.snake:
                return food
    
    def move_snake(self):
        """Move the snake based on current direction."""
        head_y, head_x = self.snake[0]
        
        if self.direction == 'UP':
            new_head = (head_y - 1, head_x)
        elif self.direction == 'DOWN':
            new_head = (head_y + 1, head_x)
        elif self.direction == 'LEFT':
            new_head = (head_y, head_x - 1)
        elif self.direction == 'RIGHT':
            new_head = (head_y, head_x + 1)
        
        # Check for collisions
        if (new_head[0] <= 0 or 
            new_head[0] >= curses.LINES - 1 or
            new_head[1] <= 0 or
            new_head[1] >= curses.COLS - 1 or
            new_head in self.snake):
            self.game_over = True
            return
        
        # Move snake
        self.snake.insert(0, new_head)
        
        # Check if food was eaten
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
        else:
            # Remove tail if no food eaten
            self.snake.pop()
    
    def change_direction(self, new_direction):
        """Change direction, preventing 180-degree turns."""
        opposite_dirs = {'UP': 'DOWN', 'DOWN': 'UP', 'LEFT': 'RIGHT', 'RIGHT': 'LEFT'}
        
        if new_direction != opposite_dirs.get(self.direction):
            self.direction = new_direction
    
    def draw(self, stdscr):
        """Draw the game screen."""
        stdscr.clear()
        
        # Draw borders
        stdscr.border()
        
        # Draw snake
        for i, (y, x) in enumerate(self.snake):
            char = 'O' if i == 0 else 'o'  # Head is O, body is o
            try:
                stdscr.addch(y, x, char)
            except:
                pass  # Ignore if trying to draw outside window
        
        # Draw food
        try:
            stdscr.addch(self.food[0], self.food[1], '@')
        except:
            pass  # Ignore if trying to draw outside window
        
        # Draw score
        stdscr.addstr(0, 2, f"Score: {self.score}")
        
        # Draw controls help
        stdscr.addstr(0, curses.COLS // 2 - 10, "Controls: Arrow Keys, P to Pause, Q to Quit")
        
        # Draw game over or paused message
        if self.game_over:
            msg = "GAME OVER! Press 'R' to Restart or 'Q' to Quit"
            y_pos = curses.LINES // 2
            x_pos = curses.COLS // 2 - len(msg) // 2
            stdscr.addstr(y_pos, x_pos, msg)
        elif self.paused:
            msg = "PAUSED - Press 'P' to Resume"
            y_pos = curses.LINES // 2
            x_pos = curses.COLS // 2 - len(msg) // 2
            stdscr.addstr(y_pos, x_pos, msg)
        
        stdscr.refresh()


def main(stdscr):
    # Setup curses
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(True)  # Non-blocking input
    curses.noecho()  # Don't echo pressed keys
    stdscr.timeout(100)  # Refresh rate (lower = faster game)
    
    # Initialize colors if available
    if curses.has_colors():
        curses.start_color()
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    
    game = SnakeGame()
    
    while True:
        # Get user input
        key = stdscr.getch()
        
        if key == ord('q') or key == ord('Q'):
            break
        elif key == ord('p') or key == ord('P'):
            game.paused = not game.paused
        elif key == ord('r') or key == ord('R'):
            if game.game_over:
                game = SnakeGame()  # Reset game
        elif not game.paused and not game.game_over:
            # Handle direction changes
            if key == curses.KEY_UP:
                game.change_direction('UP')
            elif key == curses.KEY_DOWN:
                game.change_direction('DOWN')
            elif key == curses.KEY_LEFT:
                game.change_direction('LEFT')
            elif key == curses.KEY_RIGHT:
                game.change_direction('RIGHT')
            
            # Move the snake
            if not game.game_over:
                game.move_snake()
        
        # Draw the game
        game.draw(stdscr)
        
        # If game over, slow down input polling to avoid high CPU usage
        if game.game_over:
            time.sleep(0.1)


if __name__ == "__main__":
    curses.wrapper(main)