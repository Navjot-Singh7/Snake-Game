# 🐍 Snake Game - Python Tkinter

A classic Snake game built with Python and Tkinter, featuring smooth gameplay, collision detection, and a complete restart system.

*📱 Built entirely on mobile - demonstrating game development capabilities*

## 🎮 Features

- **Classic Snake Gameplay** - Move the snake, eat food, grow longer
- **Collision Detection** - Walls and self-collision end the game
- **Score System** - 10 points per food item collected
- **Direction Controls** - Four-way movement with anti-reverse logic
- **Game Over Screen** - Clear end game notification
- **Restart Functionality** - Complete game reset without closing
- **Mobile-Friendly Controls** - Large directional buttons for touch screens

## 🛠️ Tech Stack

- **Python 3** - Core programming language
- **Tkinter** - GUI framework for game interface
- **Random** - Food placement randomization

Running the Game

```bash
python main.py
```

🎯 Game Controls

Direction Buttons:

· Up arrow key - Move Up
· Down arrow key - Move Down
· Left arrow key - Move Left
· Right arrow key - Move Right

Game Controls:

· Restart - Start a new game after game over
· Quit - Exit the application

🎨 Game Elements

· Snake - Blue rectangles that grow when eating food
· Food - Yellow circles that appear randomly
· Score - Displayed at top (10 points per food)
· Game Over - Red text displayed when snake collides

💡 Technical Implementation

Game Architecture

```python
class Snake:
    # Handles snake coordinates and body parts

class Food:
    # Manages food placement and appearance
```

Core Game Logic

· Movement System - Grid-based movement with SPACE_SIZE
· Collision Detection - Wall bounds and self-collision
· Growth Mechanism - Snake grows when food is consumed
· Game Loop - Uses window.after() for smooth animation

Anti-Reverse Logic

```python
if new_direction == "left":
    if direction != "right":  # Prevent 180-degree turns
        direction = new_direction
```

🎮 Game Rules

1. Control the snake using direction buttons
2. Eat yellow food to grow longer and increase score
3. Avoid hitting walls or the snake's own body
4. Game ends on collision, click Restart to play again

🔧 Customization Options

Easily modify game constants at the top of the file:

```python
GAME_WIDTH = 700        # Game window width
GAME_HEIGHT = 700       # Game window height  
SPEED = 200             # Game speed (lower = faster)
SPACE_SIZE = 50         # Size of snake segments and food
SNAKE_COLOR = "blue"    # Snake color
FOOD_COLOR = "yellow"   # Food color
```

🌟 Key Features

1. Smooth Animation - Consistent frame rate with window.after()
2. Complete Restart - Full game state reset without app restart
3. Input Validation - Prevents invalid direction changes
4. Clean UI - Clear score display and game over screen
5. Mobile Optimized - Large buttons perfect for touch screens


A classic game implementation demonstrating object-oriented programming and game loop mechanics - Endless fun with the timeless Snake game! 🎯