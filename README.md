# Asteroids Game - Classic Arcade Recreation

A faithful recreation of the classic Asteroids arcade game built with Python and Pygame. Navigate through space, destroy asteroids, and avoid collisions in this timeless space shooter that captures the essence of the original 1979 Atari classic.

## 🚀 Features

- **Classic Gameplay**: Authentic Asteroids experience with spaceship movement and asteroid destruction
- **Smooth Controls**: Responsive keyboard controls for movement, rotation, and shooting
- **Dynamic Asteroid System**: Asteroids split into smaller pieces when destroyed
- **Collision Detection**: Precise collision detection between player, asteroids, and shots
- **Real-time Physics**: Momentum-based movement with realistic space physics
- **Progressive Difficulty**: Asteroids spawn continuously for endless gameplay
- **Clean Graphics**: Simple, clean visual design with white outlines on black background

## 🎮 Gameplay

### Objective
Survive as long as possible by destroying asteroids while avoiding collisions. Each destroyed asteroid splits into smaller pieces, creating an increasingly challenging environment.

### Controls
- **W/S**: Move forward/backward
- **A/D**: Rotate left/right
- **SPACE**: Shoot

### Game Mechanics
- **Spaceship Movement**: Rotate and thrust in any direction
- **Momentum**: Ship continues moving in the direction of thrust
- **Asteroid Splitting**: Large asteroids break into smaller pieces when hit
- **Collision System**: Game ends when spaceship collides with any asteroid
- **Continuous Spawning**: New asteroids appear regularly to maintain challenge

## 🛠️ Technology Stack

- **Python 3.x**
- **Pygame** - Game development framework
- **Object-Oriented Design** - Clean, modular code structure
- **Sprite Groups** - Efficient collision detection and rendering
- **Vector Mathematics** - Realistic physics calculations

## 📋 Prerequisites

- **Python 3.x**
- **Pygame** library
- **UV package manager** (recommended) or pip

## 🔧 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd asteroids
```

2. Install dependencies:
```bash
# Using UV (recommended)
uv sync

# Or using pip
pip install pygame
```

## 🎯 Running the Game

```bash
python main.py
```

The game will start immediately with a spaceship in the center of the screen. Use the controls to navigate and destroy asteroids!

## 🏗️ Architecture

### Core Components

1. **Main Game Loop (`main.py`)**
   - Initializes Pygame and game window
   - Manages game state and main loop
   - Handles events and updates
   - Renders all game objects

2. **Player Class (`player.py`)**
   - Spaceship movement and rotation
   - Shooting mechanics with cooldown
   - Triangle rendering for visual representation
   - Input handling for controls

3. **Asteroid System**
   - **Asteroid Class (`asteroid.py`)**: Individual asteroid behavior
   - **AsteroidField Class (`asteroidfield.py`)**: Spawns and manages asteroids
   - Splitting mechanics when destroyed
   - Random movement patterns

4. **Projectile System (`shoot.py`)**
   - Shot creation and movement
   - Collision detection with asteroids
   - Automatic cleanup when off-screen

5. **Base Classes**
   - **CircleShape (`circleshape.py`)**: Base class for circular game objects
   - **Constants (`constants.py`)**: Game configuration and parameters

### Game Architecture Features

**Sprite Groups:**
- Efficient collision detection using Pygame sprite groups
- Separate groups for updatable and drawable objects
- Container-based sprite management

**Physics System:**
- Vector-based movement calculations
- Momentum preservation
- Realistic space physics simulation

**Collision Detection:**
- Circle-based collision detection
- Efficient sprite group collision checking
- Precise hit detection for gameplay

## 🎨 Visual Design

- **Minimalist Aesthetic**: Clean white lines on black background
- **Geometric Shapes**: Simple circles and triangles for game objects
- **Smooth Animation**: 60 FPS gameplay for fluid movement
- **Clear Visual Hierarchy**: Distinct shapes for different object types

## ⚙️ Configuration

Game parameters can be adjusted in `constants.py`:

```python
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE = 0.8  # seconds
PLAYER_RADIUS = 20
PLAYER_TURN_SPEED = 300
PLAYER_SPEED = 200
SHOT_RADIUS = 5
PLAYER_SHOOT_SPEED = 500
PLAYER_SHOOT_COOLDOWN = 0.3
```

## 📁 Project Structure

```
asteroids/
├── main.py                 # Main game loop and initialization
├── player.py               # Spaceship class and controls
├── asteroid.py             # Individual asteroid behavior
├── asteroidfield.py        # Asteroid spawning and management
├── shoot.py                # Projectile system
├── circleshape.py          # Base class for circular objects
├── constants.py            # Game configuration
├── pyproject.toml          # Project dependencies
├── uv.lock                 # Dependency lock file
└── README.md               # This file
```

## 🎯 Game Design Patterns

### Object-Oriented Design
- **Inheritance**: CircleShape base class for common functionality
- **Encapsulation**: Each class manages its own state and behavior
- **Polymorphism**: Common interface for updatable and drawable objects

### Game Loop Pattern
```python
while True:
    # Handle events
    # Update game state
    # Check collisions
    # Render frame
    # Control frame rate
```

### Component System
- **Sprite Groups**: Efficient object management
- **Container Pattern**: Automatic group membership
- **Update/Draw Separation**: Clear separation of concerns

## 🧪 Testing

Run the game and test various scenarios:

```bash
# Start the game
python main.py

# Test controls:
# - Movement: W/A/S/D keys
# - Shooting: SPACE key
# - Collision: Try hitting asteroids
# - Asteroid splitting: Shoot large asteroids
```

## 🚀 Future Enhancements

- **Scoring System**: Points for destroyed asteroids
- **Lives System**: Multiple lives with respawn
- **Power-ups**: Special weapons and abilities
- **Sound Effects**: Audio feedback for actions
- **High Score Tracking**: Persistent score records
- **Different Asteroid Types**: Various asteroid behaviors
- **Particle Effects**: Visual feedback for explosions
- **Menu System**: Start screen and game over screen

## 🎮 Game Development Concepts Demonstrated

- **Game Loop Architecture**: Main game loop with event handling
- **Sprite Management**: Efficient object rendering and updates
- **Collision Detection**: Circle-based collision algorithms
- **Physics Simulation**: Vector mathematics for movement
- **State Management**: Game state handling and transitions
- **Input Handling**: Keyboard input processing
- **Frame Rate Control**: Consistent 60 FPS gameplay

## 📄 License

This project is part of the Boot.dev curriculum and is intended for educational purposes.

## 🤝 Contributing

This is a completed Boot.dev project. For learning purposes, feel free to fork and experiment with the code!

---

**Note**: This Asteroids implementation demonstrates core game development concepts and serves as an excellent foundation for learning game programming with Python and Pygame.