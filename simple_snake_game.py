#!/usr/bin/env python3
"""
Simple Snake Game - Alternative Implementation

This version provides a basic Snake game that can run in environments 
where curses isn't fully supported. The game state is displayed as text,
and you enter directions as commands.
"""

import random
import time
import os
import sys
from typing import List, Tuple


class SimpleSnakeGame:
    def __init__(self, width: int = 20, height: int = 15):
        self.width = width
        self.height = height
        self.snake = [(height // 2, width // 2)]  # Start in middle
        self.direction = (0, 1)  # Moving right initially
        self.food = self._generate_food()
        self.score = 0
        self.game_over = False
        
    def _generate_food(self) -> Tuple[int, int]:
        """Generate food at random position not occupied by snake."""
        while True:
            pos = (random.randint(1, self.height - 2), random.randint(1, self.width - 2))
            if pos not in self.snake:
                return pos
    
    def change_direction(self, new_dir: str):
        """Change direction based on user input."""
        if new_dir == 'w' and self.direction != (1, 0):  # Can't reverse
            self.direction = (-1, 0)  # Up
        elif new_dir == 's' and self.direction != (-1, 0):
            self.direction = (1, 0)  # Down
        elif new_dir == 'a' and self.direction != (0, 1):
            self.direction = (0, -1)  # Left
        elif new_dir == 'd' and self.direction != (0, -1):
            self.direction = (0, 1)  # Right
    
    def move(self):
        """Move the snake one step."""
        if self.game_over:
            return
            
        head_y, head_x = self.snake[0]
        new_head = (head_y + self.direction[0], head_x + self.direction[1])
        
        # Check for collisions
        if (new_head[0] <= 0 or 
            new_head[0] >= self.height - 1 or
            new_head[1] <= 0 or
            new_head[1] >= self.width - 1 or
            new_head in self.snake):
            self.game_over = True
            return
        
        # Move snake
        self.snake.insert(0, new_head)
        
        # Check if food was eaten
        if new_head == self.food:
            self.score += 10
            self.food = self._generate_food()
        else:
            # Remove tail if no food eaten
            self.snake.pop()
    
    def get_board(self) -> List[List[str]]:
        """Get the current board state for display."""
        board = [['.' for _ in range(self.width)] for _ in range(self.height)]
        
        # Draw borders
        for i in range(self.height):
            board[i][0] = '#'
            board[i][self.width - 1] = '#'
        for j in range(self.width):
            board[0][j] = '#'
            board[self.height - 1][j] = '#'
        
        # Draw snake
        for i, (y, x) in enumerate(self.snake):
            board[y][x] = 'O' if i == 0 else 'o'  # Head is O, body is o
        
        # Draw food
        board[self.food[0]][self.food[1]] = '@'
        
        return board
    
    def display(self):
        """Display the current game state."""
        os.system('clear' if os.name == 'posix' else 'cls')
        
        board = self.get_board()
        
        # Print the board
        for row in board:
            print(''.join(row))
        
        print(f"\nScore: {self.score}")
        print("Controls: W (up), A (left), S (down), D (right), Q (quit)")
        if self.game_over:
            print("\n*** GAME OVER! ***")
            print("Final Score:", self.score)


def main():
    print("Welcome to Snake Game!")
    print("Press Enter to start...")
    input()
    
    game = SimpleSnakeGame()
    
    while not game.game_over:
        game.display()
        print("\nEnter direction (WASD) or Q to quit: ", end='', flush=True)
        
        try:
            # On some systems, we might need to handle input differently
            direction = input().strip().lower()
            
            if direction == 'q':
                print("Quitting game...")
                return
            
            if direction in ['w', 'a', 's', 'd']:
                game.change_direction(direction)
            
            game.move()
            
        except KeyboardInterrupt:
            print("\nQuitting game...")
            return
        except EOFError:
            print("\nInput error. Quitting game...")
            return
    
    game.display()
    print("\nThanks for playing!")


if __name__ == "__main__":
    main()