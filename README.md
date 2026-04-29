# GameZone

A cross-platform browser-based gaming platform featuring classic games - TicTacToe, Sudoku, and Chess.

## Games

- **TicTacToe** - Classic X/O game vs AI or 2 players
- **Sudoku** - Number puzzle game with 3 difficulty levels
- **Chess** - Strategic board game with AI opponent

## Features

- Single Player mode (vs AI with Easy/Medium/Hard levels)
- Multiplayer mode (2 players on same device)
- Save/Continue game progress
- Win statistics tracking
- Celebration effects on winning
- Clean dark theme UI

## Installation

### Linux (.deb)

```bash
# Install
sudo dpkg -i gamezone_1.0.0_all.deb

# Run
xdg-open /usr/share/gamezone/index.html
```

### From Source

Simply open `project/index.html` in any modern web browser.

## Requirements

- Modern web browser (Chrome, Firefox, Edge, Safari)
- No backend required - runs entirely in browser

## Data Storage

Game progress and statistics are stored in browser localStorage.
Data is automatically cleared on reinstall after uninstallation.

## Development

### Project Structure
```
gamezone/
├── SPEC.md              # Detailed specification
├── SPEC.html            # HTML version of spec
├── project/              # Source files
│   ├── index.html       # Main HTML
│   ├── game.js          # Game logic
│   └── game.css         # Styles
├── agents/              # Agent workflow specs
├── testing/             # Test files
└── packaging/           # Package builder
```

### Running Tests
```bash
cd testing
python3 run_tests.py
```

## Build Package
```bash
cd packaging
python3 pack.py
```

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-04-21 | Initial - TicTacToe + Sudoku |
| 1.1.0 | 2026-04-22 | Added Chess |
| 1.2.0 | 2026-04-29 | Final release |

## License

MIT License

## Author

GameZone Development Team