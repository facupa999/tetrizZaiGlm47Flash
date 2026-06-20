# AGENTS.md

## Project Overview

Simple Tetris game implementation in Python using Pygame. Single-file game with no external dependencies beyond Pygame.

## Entry Point

- **Main file**: `tetris.py` - Contains all game logic, rendering, and event handling

## Setup

```bash
pip install pygame
python tetris.py
```

## Key Architecture

- **Piece class**: Represents individual tetromino shapes with rotation logic
- **Tetris class**: Manages game state, grid, piece movement, and rendering
- **Constants**: Pre-calculated values for grid dimensions, colors, and offsets

## Important Implementation Details

- Game grid: 10x20 blocks, 30px each
- Piece rotation uses wall kick system (up to 2 blocks offset)
- Drop preview shows where piece will land when Space is pressed
- Score system: 100/300/500/800 points for 1/2/3/4 lines cleared
- Game over when new piece cannot spawn

## Code Style

- Constants defined at module level before class definitions
- No external configuration files
- Direct Pygame usage without abstraction layers