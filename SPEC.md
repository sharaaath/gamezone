# GameZone - Project Specification

## 1. Project Overview

### Project Name
**GameZone** - A Cross-Platform Browser-Based Gaming Platform

### Project Type
Web-based gaming application (HTML/CSS/JavaScript)

### Core Functionality
A modular gaming platform that runs in any modern web browser, featuring classic games like TicTacToe, Sudoku, and Chess, with expandable architecture for future games (Checkers, Connect Four, etc.).

### Target Users
- Casual gamers looking for quick browser-based entertainment
- Single players wanting to play against AI
- Two players wanting to play on the same device
- Single user (no user system)

---

## 2. Technology Stack

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with animations
- **JavaScript (ES6+)** - Game logic and interactivity

### Testing
- **Python 3** - Test runner and automation
- **Selenium/Playwright** - Browser automation for testing

### Build & Packaging
- **dpkg-deb** - Package builder for .deb files
- **Desktop Integration** - .desktop launcher files
- **SVG/PNG** - Icon generation

### Platform Support
- Linux (primary target for .deb)
- Any modern web browser (Chrome, Firefox, Edge, Safari)

---

## 3. UI/UX Specification

### 3.1 Screen Flow

### Page Flow - Actual Implemented
```
Page1 (#menu): [Play] [Statistics] [Quit]
    ↓ (Play click)
Page2 (#select): [TicTacToe] [Sudoku] [Chess] (Back → Page1)
    ↓ (Game selection)
[TicTacToe]: Modes → Difficulty → Game → Game Over → Play Again / Main Menu → Page2
[Sudoku]: Load → Difficulty → Game → Game Over → Play Again / Main Menu → Page2
[Chess]: Load → Modes → Difficulty → Game → Game Over → Play Again / Main Menu → Page2
```

**Keyboard Controls:**
- **ESC Key:** Removed (not used)

#### TicTacToe
```
Page1 (Main Menu) → Page2 (Game Selection) → Select (Mode) → Game Screen → End Game
```

#### Sudoku
```
Page1 (Main Menu) → Page2 (Game Selection) → Load Screen → Difficulty → Game Screen → End Game
```

#### Chess
```
Page1 (Main Menu) → Page2 (Game Selection) → Load Screen → Mode → Difficulty → Game Screen → End Game
```

#### Screens
1. **Page1 (Main Menu)**
   - Application title (GameZone)
   - "Play" button
   - "Statistics" button
   - "Quit" button

2. **Page2 (Game Selection)**
   - List of available games
   - TicTacToe
   - Sudoku
   - Chess

3. **Select (Mode Selection)** (TicTacToe & Chess)
   - Single Player (vs AI)
   - Multiplayer (Two players, same device)

4. **Load Screen** (Sudoku & Chess)
   - "New Game" button (always shown)
   - "Continue" button (only if saved unfinished game exists)

5. **Difficulty Selection** (Single Player modes)
   - Easy
   - Medium
   - Hard

6. **Game Screen**
   - Game-specific grid
   - Exit button
   - Save & Exit button (Sudoku & Chess)
   - Win messages on completion

7. **Statistics Screen**
   - Game statistics display
   - Win/Loss/Draw records

8. **End Game**
   - Win message with celebration
   - "Play Again" button
   - "Main Menu" button

#### Features Implemented
- All 3 games fully playable: TicTacToe, Sudoku, Chess
- Win messages for all games
- Statistics tracking (single user)
- No ESC key binding (removed)

### 3.2 Visual Design

#### Color Palette
| Color | Hex Code | Usage |
|-------|----------|-------|
| Primary Green | #27ae60 | Buttons, highlights |
| Accent Yellow | #f1c40f | Hover, accents |
| Dark Background | #1a1a2e | Main background |
| Card Background | #16213e | Panels, cards |
| Light Text | #ecf0f1 | Primary text |
| Muted Text | #95a5a6 | Secondary text |

#### Typography
- **Font Family:** 'Segoe UI', 'Roboto', sans-serif
- **Title Size:** 48px
- **Heading Size:** 24px
- **Body Size:** 16px
- **Button Size:** 18px

#### UI Components

##### Back Button
- **Position:** Fixed at top-left corner
- **Behavior:** Consistent across all screens
- **No animation:** Avoids center-to-corner movement

##### Game Selection Buttons
- **Default State:** Green border always visible
- **Hover Effects:** Scale up + green background on hover
- **Consistency:** Same styling for all game options

##### Game Cells (TicTacToe)
- **Default State:** Green border always visible
- **No Hover:** No hover effect on empty cells
- **Selection Only:** Visual feedback only when cell is taken

#### Visual Effects
- **Button Hover:** Scale 1.05, brightness increase
- **Card Shadows:** 0 4px 15px rgba(0, 0, 0, 0.3)
- **Transitions:** 0.3s ease for all interactive elements
- **Win Animation:** Pulse effect, celebration

### 3.3 Application Icon
- **Design:** Round circle with joystick inside
- **Green Circle:** #27ae60 background
- **Yellow Joystick:** #f1c40f
- **Sizes:** 256x256, 48x48, 32x32, 16x16

---

## 4. Games

### 4.1 TicTacToe

#### Game Rules
- Two players: X and O
- X always goes first
- Players alternate turns
- Win: 3 in a row (horizontal, vertical, diagonal)
- Draw: Board full with no winner
- **Win Message:** Display winner announcement on game end

#### AI Difficulty Levels

| Level | Algorithm | Behavior |
|-------|-----------|----------|
| Easy | Random Selection | Completely random moves |
| Medium | Mixed Strategy | 70% random, 30% smart |
| Hard | Minimax Algorithm | Unbeatable |

#### Modes
- **Single Player:** vs AI
- **Multiplayer:** Two players, same device

### 4.2 Sudoku

#### Game Rules
- 9x9 grid divided into 9 sub-grids (3x3)
- Fill with numbers 1-9
- Each row must contain 1-9
- Each column must contain 1-9
- Each 3x3 sub-grid must contain 1-9
- **Win Message:** Display completion message on puzzle solve

#### Difficulty Levels

| Level | Display |
|-------|----------|
| Easy | Easy |
| Medium | Medium |
| Hard | Hard |

#### Save/Continue
- **localStorage:** Save game progress
- **Continue:** Resume saved game
- **New Game:** Discard saved, start fresh

#### Exit Options
- **Exit:** Discard progress, return to main menu
- **Save & Exit:** Save progress, return to main menu
- Exit shows confirmation dialog

### 4.3 Chess

#### Game Rules
- Standard 8x8 chess board
- White pieces (bottom) vs Black pieces (top)
- White always moves first
- Pieces: King (K), Queen (Q), Rook (R), Bishop (B), Knight (N), Pawn (P)
- Win conditions:
  - Checkmate (King captured)
  - Stalemate (no legal moves)
- Special moves: Castling, En Passant, Pawn Promotion
- **Win Message:** Display winner/checkmate announcement

#### AI Difficulty Levels

| Level | Algorithm | Behavior |
|-------|-----------|----------|
| Easy | Random Selection | Random legal moves |
| Medium | Position Evaluation | Basic piece-square tables |
| Hard | Minimax with Alpha-Beta | 3-4 ply search, strategic play |

#### Modes
- **Single Player:** Play as White vs AI (Black)
- **Multiplayer:** Two players, same device (White/Black alternates)

#### Save/Continue
- **localStorage:** Save game state (board, turn, castling rights, en passant)
- **Continue:** Resume saved game
- **New Game:** Discard saved, start fresh

#### Features
- Visual move validation (highlight valid moves)
- Check indicator
- Move history display
- Capture tracking

---

## 5. Project Structure

```
/home/lab-pc5/desktop-games/
├── SPEC.md
├── SPEC.html
├── agents/
│   ├── agents.md
│   ├── manager.md
│   ├── developer.md
│   ├── reviewer.md
│   ├── tester.md
│   └── package.md
├── project/
│   ├── index.html
│   ├── game.js
│   └── game.css
├── testing/
│   ├── run_tests.py
│   ├── test-reports/
│   │   └── test-report.html
│   └── test_files/
│       ├── tictactoe_mainmenu.py
│       ├── tictactoe_gameselection.py
│       ├── tictactoe_modeselection.py
│       ├── tictactoe_difficulty.py
│       ├── tictactoe_gameboard.py
│       ├── tictactoe_ai.py
│       ├── tictactoe_multiplayer.py
│       ├── tictactoe_windetection.py
│       ├── tictactoe_drawdetection.py
│       ├── tictactoe_endgame.py
│       ├── tictactoe_uiux.py
│       ├── sudoku_load.py
│       ├── sudoku_difficulty.py
│       ├── sudoku_gameboard.py
│       ├── sudoku_numpad.py
│       ├── sudoku_validation.py
│       ├── sudoku_save_exit.py
│       ├── sudoku_endgame.py
│       ├── chess_load.py
│       ├── chess_modes.py
│       ├── chess_difficulty.py
│       ├── chess_gameboard.py
│       ├── chess_gameplay.py
│       ├── chess_ai.py
│       ├── chess_save.py
│       ├── chess_checkmate.py
│       ├── chess_endgame.py
│       └── chess_button_hover.py
└── packaging/
    ├── gamezone-icon.svg
    ├── gamezone-icon.png
    ├── gamezone_1.2.0_all.deb
    └── usr/
        └── share/
            ├── gamezone/
            ├── applications/
            │   └── gamezone.desktop
            └── icons/
                └── hicolor/
                    └── [sizes]/
                        └── gamezone.png
```

---

## 6. Agent Workflow

### Agent Files

| Agent | Specification File |
|-------|--------------------|
| Manager | agents/manager.md |
| Developer | agents/developer.md |
| Reviewer | agents/reviewer.md |
| Tester | agents/tester.md |
| Package | agents/package.md |

### Workflow

```
User Input
    ↓
Manager (analyze & confirm with user)
    ↓
Manager (refers respective agent file)
    ↓
Developer (write code)
    ↓
Reviewer (review code)
    ↓
Tester (test & generate report)
    ↓
Package (create .deb)
    ↓
Manager (summary to user)
```

---

## 7. Testing

### Test Files (37 total)

| Category | Test Files | Tests |
|----------|------------|-------|
| TicTacToe | 10 files | ~30 tests |
| Sudoku | 7 files | ~25 tests |
| Chess | 9 files | ~30 tests |
| UI/UX | 2 files | ~10 tests |
| **Total** | **28 files** | **~95 tests** |

### Running Tests

```bash
cd /home/lab-pc5/desktop-games/testing
python3 run_tests.py
```

---

## 8. Package Specification

| Field | Value |
|-------|-------|
| Package Name | gamezone |
| Version | 1.2.0 |
| Architecture | all |
| Section | games |
| Install Path | /usr/share/gamezone/ |

---

## 9. Future Enhancements

### Planned Games
- Checkers
- Connect Four

### Planned Features
- Online multiplayer
- Sound settings
- Theme customization

---

## 10. Acceptance Criteria

### Functional
- [x] Main menu with Play/Statistics/Quit
- [x] Game selection (TicTacToe + Sudoku + Chess)
- [x] TicTacToe: Single/Multiplayer modes
- [x] TicTacToe: Easy/Medium/Hard AI
- [x] TicTacToe: Win messages
- [x] Sudoku: Save/Continue functionality
- [x] Sudoku: Difficulty levels (Easy/Medium/Hard)
- [x] Sudoku: Exit with confirmation
- [x] Sudoku: Win messages
- [x] Chess: Single/Multiplayer modes
- [x] Chess: Easy/Medium/Hard AI
- [x] Chess: Save/Continue functionality
- [x] Chess: Checkmate/Stalemate detection
- [x] Chess: Win messages
- [x] Statistics tracking (single user)
- [x] No ESC key binding

### Visual
- [x] Green + Yellow color scheme
- [x] Clean difficulty display
- [x] Custom joystick icon
- [x] Back button fixed at top-left corner
- [x] Game selection: green border visible by default
- [x] Game selection hover: green highlight
- [x] Game cells: green border visible by default
- [x] Game cells: no hover effect on empty cells

### Packaging
- [x] .deb package created
- [x] Desktop launcher works

### Testing
- [x] 37 test files created
- [x] Comprehensive test coverage for all games

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-04-21 | Initial release - TicTacToe + Sudoku |
| 1.1.0 | 2026-04-22 | Added Chess game with AI modes |
| 1.2.0 | 2026-04-29 | Final release - All games complete, comprehensive tests |

(End of file - total 447 lines)