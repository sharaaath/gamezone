const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

function playSound(type) {
    if (audioCtx.state === 'suspended') audioCtx.resume();
    
    const oscillator = audioCtx.createOscillator();
    const gainNode = audioCtx.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioCtx.destination);
    
    switch(type) {
        case 'move':
            oscillator.frequency.setValueAtTime(440, audioCtx.currentTime);
            oscillator.frequency.exponentialRampToValueAtTime(220, audioCtx.currentTime + 0.1);
            gainNode.gain.setValueAtTime(0.2, audioCtx.currentTime);
            gainNode.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.1);
            oscillator.start(audioCtx.currentTime);
            oscillator.stop(audioCtx.currentTime + 0.1);
            break;
        case 'win':
            oscillator.frequency.setValueAtTime(523, audioCtx.currentTime);
            oscillator.frequency.setValueAtTime(659, audioCtx.currentTime + 0.15);
            oscillator.frequency.setValueAtTime(784, audioCtx.currentTime + 0.3);
            gainNode.gain.setValueAtTime(0.3, audioCtx.currentTime);
            gainNode.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.5);
            oscillator.start(audioCtx.currentTime);
            oscillator.stop(audioCtx.currentTime + 0.5);
            break;
        case 'draw':
            oscillator.frequency.setValueAtTime(392, audioCtx.currentTime);
            oscillator.frequency.setValueAtTime(349, audioCtx.currentTime + 0.2);
            gainNode.gain.setValueAtTime(0.2, audioCtx.currentTime);
            gainNode.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.4);
            oscillator.start(audioCtx.currentTime);
            oscillator.stop(audioCtx.currentTime + 0.4);
            break;
        case 'sudoku-place':
            oscillator.frequency.setValueAtTime(600, audioCtx.currentTime);
            oscillator.frequency.exponentialRampToValueAtTime(400, audioCtx.currentTime + 0.08);
            gainNode.gain.setValueAtTime(0.15, audioCtx.currentTime);
            gainNode.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.08);
            oscillator.start(audioCtx.currentTime);
            oscillator.stop(audioCtx.currentTime + 0.08);
            break;
        case 'sudoku-win':
            [523, 659, 784, 1047].forEach((freq, i) => {
                setTimeout(() => {
                    const osc = audioCtx.createOscillator();
                    const gain = audioCtx.createGain();
                    osc.connect(gain);
                    gain.connect(audioCtx.destination);
                    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
                    gain.gain.setValueAtTime(0.2, audioCtx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.2);
                    osc.start(audioCtx.currentTime);
                    osc.stop(audioCtx.currentTime + 0.2);
                }, i * 150);
            });
            break;
    }
}

const WIN_COMBINATIONS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
];

let gameState = {
    board: Array(9).fill(''),
    currentPlayer: 'X',
    isGameOver: false,
    mode: 'single',
    difficulty: 'medium',
    selectedGame: 'tictactoe'
};

let redirectTimer = null;

let sudokuState = {
    solution: [],
    puzzle: [],
    playerGrid: [],
    selectedCell: null,
    difficulty: 'easy',
    isComplete: false
};

const CURRENT_VERSION = '1.0.0';

function checkVersion() {
    localStorage.setItem('gamezone_version', CURRENT_VERSION);
}

function init() {
    checkVersion();
    
    if (localStorage.getItem('gamezone_first_install')) {
        localStorage.removeItem('sudokuSave');
        localStorage.removeItem('chessSave');
    }
    localStorage.setItem('gamezone_first_install', 'true');
    
    if (!localStorage.getItem('gamezone_stats')) {
        localStorage.setItem('gamezone_stats', JSON.stringify({
            tictactoe: { wins: 0, losses: 0, draws: 0 },
            sudoku: { wins: 0, losses: 0, draws: 0 },
            chess: { wins: 0, losses: 0, draws: 0 }
        }));
    }
    
    showScreen('menu');
}

let navigationHistory = [];

function showScreen(screenId) {
    const currentScreen = document.querySelector('.screen.active');
    if (currentScreen && currentScreen.id !== screenId) {
        navigationHistory.push(currentScreen.id);
    }
    document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
    const screen = document.getElementById(screenId);
    screen.classList.add('active');
}

function goBack() {
    if (navigationHistory.length > 0) {
        const previousScreen = navigationHistory.pop();
        document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
        const screen = document.getElementById(previousScreen);
        if (screen) {
            screen.classList.add('active');
        } else {
            showScreen('menu');
        }
    } else {
        showScreen('menu');
    }
}

function updateStats(result, game) {
    try {
        const statsJson = localStorage.getItem('gamezone_stats');
        let stats = statsJson ? JSON.parse(statsJson) : {
            tictactoe: { wins: 0, losses: 0, draws: 0 },
            sudoku: { wins: 0, losses: 0, draws: 0 },
            chess: { wins: 0, losses: 0, draws: 0 }
        };
        if (!stats[game]) {
            stats[game] = { wins: 0, losses: 0, draws: 0 };
        }
        if (result === 'win') stats[game].wins++;
        else if (result === 'loss') stats[game].losses++;
        else if (result === 'draw') stats[game].draws++;
        localStorage.setItem('gamezone_stats', JSON.stringify(stats));
    } catch (e) {
        console.error('Failed to update stats:', e);
    }
}

function renderStats() {
    const statsList = document.getElementById('statsList');
    try {
        const statsJson = localStorage.getItem('gamezone_stats');
        const stats = statsJson ? JSON.parse(statsJson) : {
            tictactoe: { wins: 0, losses: 0, draws: 0 },
            sudoku: { wins: 0, losses: 0, draws: 0 },
            chess: { wins: 0, losses: 0, draws: 0 }
        };
        const ttt = stats.tictactoe || { wins: 0, losses: 0, draws: 0 };
        const sud = stats.sudoku || { wins: 0, losses: 0, draws: 0 };
        const chess = stats.chess || { wins: 0, losses: 0, draws: 0 };
        statsList.innerHTML = `
            <div class="stat-row header"><span class="stat-username">Statistics</span></div>
            <div class="stat-row"><span class="stat-username">TicTacToe:</span><span class="stat-wins">${ttt.wins}W</span><span class="stat-losses">-${ttt.losses}L</span><span class="stat-draws">-${ttt.draws}D</span></div>
            <div class="stat-row"><span class="stat-username">Sudoku:</span><span class="stat-wins">${sud.wins}W</span><span class="stat-losses">-${sud.losses}L</span><span class="stat-draws">-${sud.draws}D</span></div>
            <div class="stat-row"><span class="stat-username">Chess:</span><span class="stat-wins">${chess.wins}W</span><span class="stat-losses">-${chess.losses}L</span><span class="stat-draws">-${chess.draws}D</span></div>
        `;
    } catch (e) {
        statsList.innerHTML = '<p style="color: var(--text-muted);">No statistics yet</p>';
    }
}



function startGame() {
    gameState.board = Array(9).fill('');
    gameState.currentPlayer = 'X';
    gameState.isGameOver = false;
    const indicator = document.getElementById('turnIndicator');
    if (indicator) indicator.dataset.thinking = 'false';
    renderBoard();
    updateTurnIndicator();
    showScreen('game');
}

function selectGame(game) {
    gameState.selectedGame = game;
    showScreen('modes');
}

function selectMode(mode) {
    gameState.mode = mode;
    if (mode === 'single') {
        showScreen('difficulty');
    } else {
        startGame();
    }
}

function selectDifficulty(diff) {
    gameState.difficulty = diff;
    startGame();
}

function renderBoard() {
    const board = document.getElementById('board');
    board.innerHTML = '';
    gameState.board.forEach((cell, i) => {
        const cellEl = document.createElement('button');
        cellEl.className = `cell ${cell.toLowerCase()}`;
        if (cell) cellEl.classList.add('taken');
        cellEl.textContent = cell;
        cellEl.addEventListener('click', () => handleMove(i));
        board.appendChild(cellEl);
    });
}

function updateTurnIndicator() {
    const indicator = document.getElementById('turnIndicator');
    const symbol = document.getElementById('turnSymbol');
    if (indicator && symbol) {
        symbol.textContent = gameState.currentPlayer;
    }
}

function showAiThinking() {
    const indicator = document.getElementById('turnIndicator');
    const symbol = document.getElementById('turnSymbol');
    if (indicator && symbol) {
        indicator.dataset.thinking = 'true';
        symbol.textContent = '...';
    }
}

function handleMove(index) {
    if (gameState.isGameOver || gameState.board[index]) return;
    
    makeMove(index, gameState.currentPlayer);
    playSound('move');
    
    if (checkGameOver()) return;
    
    if (gameState.mode === 'single' && gameState.currentPlayer === 'X') {
        showAiThinking();
        setTimeout(aiMove, 500);
    } else {
        gameState.currentPlayer = gameState.currentPlayer === 'X' ? 'O' : 'X';
        updateTurnIndicator();
    }
}

function makeMove(index, player) {
    gameState.board[index] = player;
    const cells = document.querySelectorAll('.cell');
    cells[index].textContent = player;
    cells[index].classList.add(player.toLowerCase(), 'taken');
}

function checkGameOver() {
    for (const combo of WIN_COMBINATIONS) {
        const [a, b, c] = combo;
        if (gameState.board[a] && 
            gameState.board[a] === gameState.board[b] && 
            gameState.board[a] === gameState.board[c]) {
            endGame(gameState.board[a], combo);
            return true;
        }
    }
    
    if (!gameState.board.includes('')) {
        endGame('draw');
        return true;
    }
    
    return false;
}

function endGame(winner, combo) {
    gameState.isGameOver = true;
    
    if (gameState.mode === 'single') {
        if (winner === 'draw') {
            updateStats('draw', 'tictactoe');
        } else if (winner === 'X') {
            updateStats('win', 'tictactoe');
        } else if (winner === 'O') {
            updateStats('loss', 'tictactoe');
        }
    }
    
    showScreen('gameover');
    
    if (winner === 'draw') {
        const message = gameState.mode === 'single' ? 'Draw!' : "It's a Draw!";
        document.getElementById('winnerText').innerHTML = `Winner: Draw!<br>Result: ${gameState.mode === 'single' ? 'Draw!' : "It's a Draw!"}`;
        document.getElementById('winnerText').className = 'draw-message';
        playSound('draw');
    } else {
        const winnerName = winner === 'X' ? 'X' : 'O';
        const result = gameState.mode === 'single' 
            ? (winner === 'X' ? 'You Won!' : 'You Lost!')
            : `${winner} Wins!`;
        document.getElementById('winnerText').innerHTML = `Winner: ${winnerName} Wins!<br>Result: ${result}`;
        document.getElementById('winnerText').className = 'winner-message';
        if (combo) {
            const cells = document.querySelectorAll('.cell');
            combo.forEach(i => cells[i].classList.add('winner'));
        }
        createCelebration(true, 'tictactoe');
        playSound('win');
    }
    
    redirectTimer = setTimeout(() => showScreen('select'), 5000);
}

function aiMove() {
    const available = getAvailableMoves();
    if (available.length === 0) return;
    
    let move;
    switch(gameState.difficulty) {
        case 'easy':
            move = getEasyMove();
            break;
        case 'medium':
            move = getMediumMove();
            break;
        case 'hard':
            move = getHardMove();
            break;
    }
    if (move === -1 || move === undefined) return;
    
    makeMove(move, 'O');
    playSound('move');
    
    if (checkGameOver()) return;
    
    gameState.currentPlayer = 'X';
    const indicator = document.getElementById('turnIndicator');
    if (indicator) indicator.dataset.thinking = 'false';
    updateTurnIndicator();
}

function getEasyMove() {
    const available = getAvailableMoves();
    if (available.length === 0) return -1;
    return available[Math.floor(Math.random() * available.length)];
}

function getMediumMove() {
    const available = getAvailableMoves();
    
    if (available.length === 0) return -1;
    
    if (Math.random() < 0.3) {
        const smartMove = getSmartMove();
        if (smartMove !== -1 && available.includes(smartMove)) return smartMove;
    }
    
    return available[Math.floor(Math.random() * available.length)];
}

function getSmartMove() {
    for (const combo of WIN_COMBINATIONS) {
        const [a, b, c] = combo;
        const line = [gameState.board[a], gameState.board[b], gameState.board[c]];
        const oCount = line.filter(cell => cell === 'O').length;
        const emptyCount = line.filter(cell => cell === '').length;
        
        if (oCount === 2 && emptyCount === 1) {
            return combo[line.indexOf('')];
        }
    }
    
    for (const combo of WIN_COMBINATIONS) {
        const [a, b, c] = combo;
        const line = [gameState.board[a], gameState.board[b], gameState.board[c]];
        const xCount = line.filter(cell => cell === 'X').length;
        const emptyCount = line.filter(cell => cell === '').length;
        
        if (xCount === 2 && emptyCount === 1) {
            return combo[line.indexOf('')];
        }
    }
    
    const center = 4;
    if (gameState.board[center] === '') return center;
    
    const corners = [0, 2, 6, 8];
    const availableCorners = corners.filter(i => gameState.board[i] === '');
    if (availableCorners.length > 0) {
        return availableCorners[Math.floor(Math.random() * availableCorners.length)];
    }
    
    return -1;
}

function getHardMove() {
    let bestScore = -Infinity;
    let bestMove = 4;
    
    const available = getAvailableMoves();
    
    for (const move of available) {
        gameState.board[move] = 'O';
        const score = minimax(gameState.board, 0, false, -Infinity, Infinity);
        gameState.board[move] = '';
        
        if (score > bestScore) {
            bestScore = score;
            bestMove = move;
        }
    }
    
    return bestMove;
}

function minimax(board, depth, isMaximizing, alpha, beta) {
    const winner = checkWinner(board);
    if (winner === 'O') return 10 - depth;
    if (winner === 'X') return depth - 10;
    if (!board.includes('')) return 0;
    
    const available = getAvailableMoves();
    
    if (isMaximizing) {
        let maxScore = -Infinity;
        for (const move of available) {
            board[move] = 'O';
            const score = minimax(board, depth + 1, false, alpha, beta);
            board[move] = '';
            maxScore = Math.max(score, maxScore);
            alpha = Math.max(alpha, score);
            if (beta <= alpha) break;
        }
        return maxScore;
    } else {
        let minScore = Infinity;
        for (const move of available) {
            board[move] = 'X';
            const score = minimax(board, depth + 1, true, alpha, beta);
            board[move] = '';
            minScore = Math.min(score, minScore);
            beta = Math.min(beta, score);
            if (beta <= alpha) break;
        }
        return minScore;
    }
}

function checkWinner(board) {
    for (const combo of WIN_COMBINATIONS) {
        const [a, b, c] = combo;
        if (board[a] && board[a] === board[b] && board[a] === board[c]) {
            return board[a];
        }
    }
    return null;
}

function getAvailableMoves() {
    return gameState.board.map((cell, i) => cell === '' ? i : -1).filter(i => i !== -1);
}

function resetToMenu() {
    showScreen('menu');
}

function playAgain() {
    gameState.board = Array(9).fill('');
    gameState.currentPlayer = 'X';
    gameState.isGameOver = false;
    const indicator = document.getElementById('turnIndicator');
    if (indicator) indicator.dataset.thinking = 'false';
    renderBoard();
    updateTurnIndicator();
    showScreen('game');
}

document.getElementById('playBtn').addEventListener('click', () => {
    showScreen('select');
});
document.getElementById('quitBtn').addEventListener('click', () => window.close());
document.getElementById('backFromGame').addEventListener('click', () => showScreen('select'));
document.getElementById('backToMenuFromSelect').addEventListener('click', () => {
    showScreen('menu');
});
document.getElementById('backToModes').addEventListener('click', () => showScreen('modes'));
document.getElementById('backToSelect').addEventListener('click', () => showScreen('select'));
document.getElementById('playAgainBtn').addEventListener('click', () => {
    if (redirectTimer) clearTimeout(redirectTimer);
    playAgain();
});
document.getElementById('mainMenuBtn').addEventListener('click', () => {
    if (redirectTimer) clearTimeout(redirectTimer);
    resetToMenu();
});

document.getElementById('statsBtn').addEventListener('click', () => {
    renderStats();
    showScreen('statistics');
});
document.getElementById('backToMenuStats').addEventListener('click', () => {
    showScreen('menu');
});

document.querySelectorAll('.game-item').forEach(item => {
    item.addEventListener('click', () => {
        const game = item.dataset.game;
        if (game === 'tictactoe') {
            selectGame('tictactoe');
        } else if (game === 'sudoku') {
            showSudokuLoad();
        } else if (game === 'chess') {
            showChessLoad();
        }
    });
});

document.querySelectorAll('.mode-btn').forEach(btn => {
    btn.addEventListener('click', () => selectMode(btn.dataset.mode));
});

document.querySelectorAll('.diff-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        if (gameState.selectedGame === 'tictactoe') {
            selectDifficulty(btn.dataset.difficulty);
        } else if (gameState.selectedGame === 'sudoku') {
            selectSudokuDifficulty(btn.dataset.difficulty);
        } else if (gameState.selectedGame === 'chess') {
            selectChessDifficulty(btn.dataset.difficulty);
        }
    });
});

const SAVE_DIR = '/usr/share/gamezone';

function createCelebration(win, gameName) {
    const container = document.createElement('div');
    container.className = 'confetti-container';
    container.id = 'confettiContainer';
    
    const colors = ['#e74c3c', '#3498db', '#2ecc71', '#f1c40f', '#9b59b6', '#e67e22'];
    
    for (let i = 0; i < 20; i++) {
        const confetti = document.createElement('div');
        confetti.className = `confetti-piece ${i % 2 === 0 ? 'confetti-left' : 'confetti-right'}`;
        confetti.style.background = colors[Math.floor(Math.random() * colors.length)];
        confetti.style.left = `${Math.random() * 100}%`;
        confetti.style.animationDelay = `${Math.random() * 2}s`;
        confetti.style.animationDuration = `${2 + Math.random() * 2}s`;
        container.appendChild(confetti);
    }
    
    for (let i = 0; i < 6; i++) {
        const balloon = document.createElement('div');
        const balloonColors = ['#e74c3c', '#3498db', '#2ecc71', '#f1c40f', '#9b59b6'];
        balloon.className = `balloon ${i % 2 === 0 ? 'balloon-left' : 'balloon-right'}`;
        balloon.style.background = balloonColors[i % balloonColors.length];
        balloon.style.left = i % 2 === 0 ? `${5 + Math.random() * 15}%` : `${80 + Math.random() * 15}%`;
        balloon.style.animationDelay = `${Math.random() * 1.5}s`;
        container.appendChild(balloon);
    }
    
    document.body.appendChild(container);
    
    setTimeout(() => {
        const existing = document.getElementById('confettiContainer');
        if (existing) existing.remove();
    }, 5000);
}

function loadFromFile(filename) {
    return localStorage.getItem(filename.replace('.txt', ''));
}

function saveToFile(filename, data) {
    localStorage.setItem(filename.replace('.txt', ''), data);
    return true;
}

function showSudokuLoad() {
    gameState.selectedGame = 'sudoku';
    const continueBtn = document.getElementById('sudokuContinue');
    const savedGame = loadFromFile('sudokuSave.txt');
    if (savedGame) {
        continueBtn.style.display = 'block';
    } else {
        continueBtn.style.display = 'none';
    }
    showScreen('sudoku-load');
}



function startSudokuContinue() {
    const savedGame = loadFromFile('sudokuSave.txt');
    if (savedGame) {
        const data = JSON.parse(savedGame);
        sudokuState.solution = data.solution;
        sudokuState.puzzle = data.puzzle;
        sudokuState.playerGrid = data.playerGrid;
        sudokuState.difficulty = data.difficulty;
        sudokuState.isComplete = false;
        renderSudokuBoard();
        document.getElementById('sudokuDifficultyDisplay').textContent = 
            sudokuState.difficulty.charAt(0).toUpperCase() + sudokuState.difficulty.slice(1);
        showScreen('sudoku-game');
    }
}

function selectSudokuDifficulty(diff) {
    loadFromFile('sudokuSave.txt');
    sudokuState.difficulty = diff;
    generateSudoku(diff);
    renderSudokuBoard();
    document.getElementById('sudokuDifficultyDisplay').textContent = 
        diff.charAt(0).toUpperCase() + diff.slice(1);
    showScreen('sudoku-game');
}

function startSudokuNewGame() {
    localStorage.removeItem('sudokuSave');
    showScreen('sudoku-difficulty');
}

function generateSudoku(difficulty) {
    const solution = generateSolvedGrid();
    sudokuState.solution = [...solution];
    
    let clues;
    switch(difficulty) {
        case 'easy': clues = 35 + Math.floor(Math.random() * 6); break;
        case 'medium': clues = 30 + Math.floor(Math.random() * 5); break;
        case 'hard': clues = 25 + Math.floor(Math.random() * 5); break;
        default: clues = 35;
    }
    
    const cellsToRemove = 81 - clues;
    sudokuState.puzzle = [...solution];
    const indices = [...Array(81).keys()];
    shuffleArray(indices);
    
    for (let i = 0; i < cellsToRemove; i++) {
        sudokuState.puzzle[indices[i]] = 0;
    }
    
    sudokuState.playerGrid = [...sudokuState.puzzle];
    sudokuState.selectedCell = null;
    sudokuState.isComplete = false;
}

function generateSolvedGrid() {
    const grid = Array(81).fill(0);
    fillGrid(grid);
    return grid;
}

function fillGrid(grid) {
    const emptyIndex = grid.indexOf(0);
    if (emptyIndex === -1) return true;
    
    const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9];
    shuffleArray(numbers);
    
    for (const num of numbers) {
        if (isValidPlacement(grid, emptyIndex, num)) {
            grid[emptyIndex] = num;
            if (fillGrid(grid)) return true;
            grid[emptyIndex] = 0;
        }
    }
    return false;
}

function isValidPlacement(grid, index, num) {
    const row = Math.floor(index / 9);
    const col = index % 9;
    
    for (let i = 0; i < 9; i++) {
        if (grid[row * 9 + i] === num) return false;
    }
    
    for (let i = 0; i < 9; i++) {
        if (grid[i * 9 + col] === num) return false;
    }
    
    const boxRow = Math.floor(row / 3) * 3;
    const boxCol = Math.floor(col / 3) * 3;
    for (let i = 0; i < 3; i++) {
        for (let j = 0; j < 3; j++) {
            if (grid[(boxRow + i) * 9 + (boxCol + j)] === num) return false;
        }
    }
    
    return true;
}

function shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
}

function renderSudokuBoard() {
    const board = document.getElementById('sudoku-board');
    board.innerHTML = '';
    
    for (let i = 0; i < 81; i++) {
        const cell = document.createElement('div');
        cell.className = 'sudoku-cell';
        cell.dataset.index = i;
        
        const row = Math.floor(i / 9);
        const col = i % 9;
        
        if ((col + 1) % 3 === 0 && col < 8) cell.classList.add('border-right');
        if ((row + 1) % 3 === 0 && row < 8) cell.classList.add('border-bottom');
        
        if ((col + 1) % 3 === 0 && col < 8) cell.classList.add('sudoku-border-3x3');
        if ((row + 1) % 3 === 0 && row < 8) cell.classList.add('sudoku-border-3x3');
        
        if (sudokuState.puzzle[i] !== 0) {
            cell.classList.add('locked');
            cell.textContent = sudokuState.puzzle[i];
        } else if (sudokuState.playerGrid[i] !== 0) {
            cell.textContent = sudokuState.playerGrid[i];
            cell.classList.add('filled');
        }
        
        if (sudokuState.selectedCell === i) {
            cell.classList.add('selected');
        }
        
        const conflicts = getConflicts(i);
        if (conflicts.length > 0 && sudokuState.playerGrid[i] !== 0) {
            cell.classList.add('conflict');
        }
        
        cell.addEventListener('click', () => selectSudokuCell(i));
        board.appendChild(cell);
    }
}

function getConflicts(index) {
    const conflicts = [];
    const value = sudokuState.playerGrid[index];
    if (value === 0) return conflicts;
    
    const row = Math.floor(index / 9);
    const col = index % 9;
    
    for (let i = 0; i < 9; i++) {
        const idx = row * 9 + i;
        if (idx !== index && sudokuState.playerGrid[idx] === value) {
            conflicts.push(idx);
        }
    }
    
    for (let i = 0; i < 9; i++) {
        const idx = i * 9 + col;
        if (idx !== index && sudokuState.playerGrid[idx] === value) {
            conflicts.push(idx);
        }
    }
    
    const boxRow = Math.floor(row / 3) * 3;
    const boxCol = Math.floor(col / 3) * 3;
    for (let i = 0; i < 3; i++) {
        for (let j = 0; j < 3; j++) {
            const idx = (boxRow + i) * 9 + (boxCol + j);
            if (idx !== index && sudokuState.playerGrid[idx] === value) {
                conflicts.push(idx);
            }
        }
    }
    
    return conflicts;
}

function selectSudokuCell(index) {
    if (sudokuState.puzzle[index] !== 0) return;
    
    sudokuState.selectedCell = index;
    renderSudokuBoard();
}

function placeSudokuNumber(num) {
    if (sudokuState.selectedCell === null) return;
    if (sudokuState.puzzle[sudokuState.selectedCell] !== 0) return;
    
    sudokuState.playerGrid[sudokuState.selectedCell] = num;
    playSound('sudoku-place');
    renderSudokuBoard();
    checkSudokuWin();
}

function checkSudokuWin() {
    for (let i = 0; i < 81; i++) {
        if (sudokuState.playerGrid[i] === 0) return;
        if (sudokuState.playerGrid[i] !== sudokuState.solution[i]) return;
    }
    
    sudokuState.isComplete = true;
    
    updateStats('win', 'sudoku');
    
    document.getElementById('winnerText').innerHTML = `Winner: You Won!<br>Result: You Won!`;
    document.getElementById('winnerText').className = 'winner-message';
    
    createCelebration(true, 'sudoku');
    playSound('sudoku-win');
    redirectTimer = setTimeout(() => showScreen('select'), 5000);
}

function saveSudokuGame() {
    const saveData = {
        solution: sudokuState.solution,
        puzzle: sudokuState.puzzle,
        playerGrid: sudokuState.playerGrid,
        difficulty: sudokuState.difficulty,
        timestamp: Date.now()
    };
    saveToFile('sudokuSave.txt', JSON.stringify(saveData));
}

function exitSudoku(save) {
    if (save) {
        saveSudokuGame();
    } else {
        localStorage.removeItem('sudokuSave');
    }
    sudokuState.selectedCell = null;
    showScreen('select');
}

function sudokuPlayAgain() {
    showScreen('sudoku-difficulty');
}

document.getElementById('backToSelectSudoku').addEventListener('click', () => showScreen('select'));
document.getElementById('backToSudokuLoad').addEventListener('click', showSudokuLoad);
document.getElementById('sudokuNewGame').addEventListener('click', startSudokuNewGame);
document.getElementById('sudokuContinue').addEventListener('click', startSudokuContinue);
document.getElementById('sudokuExitBtn').addEventListener('click', () => {
    if (confirm('Exit will discard your progress. Are you sure?')) {
        exitSudoku(false);
    }
});
document.getElementById('sudokuSaveExit').addEventListener('click', () => exitSudoku(true));
document.getElementById('sudokuPlayAgain').addEventListener('click', () => {
    if (redirectTimer) clearTimeout(redirectTimer);
    sudokuPlayAgain();
});
document.getElementById('sudokuMainMenu').addEventListener('click', () => {
    if (redirectTimer) clearTimeout(redirectTimer);
    sudokuState.selectedCell = null;
    showScreen('menu');
});

document.querySelectorAll('.num-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const num = parseInt(btn.dataset.num);
        placeSudokuNumber(num);
    });
});

document.addEventListener('keydown', (e) => {
    if (document.getElementById('sudoku-game').classList.contains('active')) {
        if (e.key >= '1' && e.key <= '9') {
            placeSudokuNumber(parseInt(e.key));
        } else if (e.key === 'Backspace' || e.key === 'Delete' || e.key === '0') {
            placeSudokuNumber(0);
        }
    }
});

let chessState = {
    board: [],
    currentPlayer: 'white',
    selectedCell: null,
    validMoves: [],
    mode: 'single',
    difficulty: 'medium',
    isGameOver: false,
    isNewGame: false,
    castlingRights: { white: { kingside: true, queenside: true }, black: { kingside: true, queenside: true } },
    enPassantTarget: null,
    halfMoveClock: 0,
    fullMoveNumber: 1
};

const CHESS_PIECES = {
    white: { king: '♔', queen: '♕', rook: '♖', bishop: '♗', knight: '♘', pawn: '♙' },
    black: { king: '♚', queen: '♛', rook: '♜', bishop: '♝', knight: '♞', pawn: '♟' }
};

const INITIAL_BOARD = [
    ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
    ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
    ['', '', '', '', '', '', '', ''],
    ['', '', '', '', '', '', '', ''],
    ['', '', '', '', '', '', '', ''],
    ['', '', '', '', '', '', '', ''],
    ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
    ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
];

function showChessLoad() {
    gameState.selectedGame = 'chess';
    const continueBtn = document.getElementById('chessContinue');
    const savedGame = loadFromFile('chessSave.txt');
    if (savedGame) {
        continueBtn.style.display = 'block';
    } else {
        continueBtn.style.display = 'none';
    }
    showScreen('chess-load');
}

function showChessModes() {
    showScreen('chess-modes');
}

function selectChessMode(mode) {
    chessState.mode = mode;
    if (mode === 'single') {
        showScreen('chess-difficulty');
    } else {
        chessState.difficulty = null;
        startChessGame();
    }
}

function selectChessDifficulty(diff) {
    chessState.difficulty = diff;
    startChessGame();
}

function startChessGame() {
    const savedGame = loadFromFile('chessSave.txt');
    if (savedGame && !chessState.isNewGame) {
        const data = JSON.parse(savedGame);
        chessState.board = data.board;
        chessState.currentPlayer = data.currentPlayer;
        chessState.mode = data.mode;
        chessState.difficulty = data.difficulty;
        chessState.castlingRights = data.castlingRights;
        chessState.enPassantTarget = data.enPassantTarget;
    } else {
        chessState.board = JSON.parse(JSON.stringify(INITIAL_BOARD));
        chessState.currentPlayer = 'white';
        chessState.castlingRights = { white: { kingside: true, queenside: true }, black: { kingside: true, queenside: true } };
        chessState.enPassantTarget = null;
    }
    chessState.selectedCell = null;
    chessState.validMoves = [];
    chessState.isGameOver = false;
    chessState.isNewGame = false;
    
    updateChessModeDisplay();
    renderChessBoard();
    showScreen('chess-game');
}

function updateChessModeDisplay() {
    const display = document.getElementById('chessModeDisplay');
    if (display) {
        if (chessState.mode === 'multi') {
            display.textContent = 'Two Player';
        } else {
            const diff = chessState.difficulty ? chessState.difficulty.charAt(0).toUpperCase() + chessState.difficulty.slice(1) : 'Medium';
            display.textContent = `vs AI - ${diff}`;
        }
    }
}

function renderChessBoard() {
    const board = document.getElementById('chess-board');
    board.innerHTML = '';
    
    const kingPos = findKing(chessState.currentPlayer);
    const inCheck = isKingInCheck(kingPos, chessState.currentPlayer);
    
    const checkStatus = document.getElementById('chessCheckStatus');
    if (inCheck) {
        checkStatus.textContent = 'Check!';
        checkStatus.classList.add('visible');
    } else {
        checkStatus.textContent = '';
        checkStatus.classList.remove('visible');
    }
    
    for (let row = 0; row < 8; row++) {
        for (let col = 0; col < 8; col++) {
            const cell = document.createElement('div');
            cell.className = `chess-cell ${(row + col) % 2 === 0 ? 'light' : 'dark'}`;
            cell.dataset.row = row;
            cell.dataset.col = col;
            
            const piece = chessState.board[row][col];
            if (piece) {
                const color = piece === piece.toUpperCase() ? 'white' : 'black';
                const pieceType = piece.toLowerCase();
                const pieceSpan = document.createElement('span');
                pieceSpan.className = `chess-piece ${color}`;
                pieceSpan.textContent = CHESS_PIECES[color][getPieceType(pieceType)];
                cell.appendChild(pieceSpan);
            }
            
            const isSelected = chessState.selectedCell && chessState.selectedCell.row === row && chessState.selectedCell.col === col;
            if (isSelected) {
                cell.classList.add('selected');
            }
            
            if (inCheck && kingPos && kingPos.row === row && kingPos.col === col) {
                cell.classList.add('check');
            }
            
            if (chessState.validMoves.some(m => m.row === row && m.col === col)) {
                if (piece) {
                    cell.classList.add('valid-capture');
                } else {
                    cell.classList.add('valid-move');
                }
            }
            
            cell.addEventListener('click', () => handleChessClick(row, col));
            board.appendChild(cell);
        }
    }
}

function getPieceType(piece) {
    const map = { k: 'king', q: 'queen', r: 'rook', b: 'bishop', n: 'knight', p: 'pawn' };
    return map[piece.toLowerCase()] || piece;
}

function handleChessClick(row, col) {
    if (chessState.isGameOver) return;
    
    const piece = chessState.board[row][col];
    const color = piece ? (piece === piece.toUpperCase() ? 'white' : 'black') : null;
    
    if (chessState.selectedCell) {
        const move = chessState.validMoves.find(m => m.row === row && m.col === col);
        if (move) {
            makeChessMove(chessState.selectedCell.row, chessState.selectedCell.col, row, col);
            return;
        }
    }
    
    if (piece && color === chessState.currentPlayer) {
        chessState.selectedCell = { row, col };
        chessState.validMoves = getValidMoves(row, col, chessState.currentPlayer);
        renderChessBoard();
    } else {
        chessState.selectedCell = null;
        chessState.validMoves = [];
        renderChessBoard();
    }
}

function makeChessMove(fromRow, fromCol, toRow, toCol) {
    const piece = chessState.board[fromRow][fromCol];
    const captured = chessState.board[toRow][toCol];
    
    chessState.board[toRow][toCol] = piece;
    chessState.board[fromRow][fromCol] = '';
    
    if (piece.toLowerCase() === 'p' && (toRow === 0 || toRow === 7)) {
        chessState.board[toRow][toCol] = piece.toUpperCase() === piece ? 'Q' : 'q';
    }
    
    playSound('move');
    
    const opponent = chessState.currentPlayer === 'white' ? 'black' : 'white';
    
    const kingPos = findKing(opponent);
    const checkmate = isCheckmate(opponent);
    const stalemate = isStalemate(opponent);
    
    if (checkmate) {
        chessState.isGameOver = true;
        const winColor = chessState.currentPlayer === 'white' ? 'White' : 'Black';
        const result = chessState.mode === 'multi' 
            ? `${winColor} Wins!`
            : (chessState.currentPlayer === 'white' ? 'You Won!' : 'You Lost!');
        document.getElementById('chessWinnerText').innerHTML = `Winner: ${winColor} Wins!<br>Result: ${result}`;
        
        if (chessState.mode === 'single') {
            const playerWon = chessState.currentPlayer === 'white';
            updateStats(playerWon ? 'win' : 'loss', 'chess');
        }
        
        playSound('win');
        showScreen('chess-gameover');
        setTimeout(() => createCelebration(true, 'chess'), 0);
        redirectTimer = setTimeout(() => showScreen('select'), 5000);
        return;
    }
    
    if (stalemate) {
        chessState.isGameOver = true;
        const result = chessState.mode === 'single' ? 'Draw!' : "It's a Draw!";
        document.getElementById('chessWinnerText').innerHTML = `Winner: Draw!<br>Result: ${result}`;
        
        if (chessState.mode === 'single') {
            updateStats('draw', 'chess');
        }
        
        playSound('draw');
        showScreen('chess-gameover');
        setTimeout(() => createCelebration(true, 'chess'), 0);
        redirectTimer = setTimeout(() => showScreen('select'), 5000);
        return;
    }
    
    chessState.currentPlayer = opponent;
    chessState.selectedCell = null;
    chessState.validMoves = [];
    
    renderChessBoard();
    
    if (chessState.mode === 'single' && chessState.currentPlayer === 'black') {
        setTimeout(makeAiChessMove, 500);
    }
}

function makeAiChessMove() {
    if (chessState.isGameOver) return;
    
    let move;
    switch (chessState.difficulty) {
        case 'easy':
            move = getRandomChessMove();
            break;
        case 'medium':
            move = Math.random() < 0.3 ? getSmartChessMove() : getRandomChessMove();
            if (!move) move = getRandomChessMove();
            break;
        case 'hard':
            move = getBestChessMove();
            if (!move) move = getRandomChessMove();
            break;
    }
    
    if (move) {
        makeChessMove(move.fromRow, move.fromCol, move.toRow, move.toCol);
    }
}

function getRandomChessMove() {
    const moves = getAllPossibleMoves('black');
    if (moves.length === 0) return null;
    
    const safeMoves = moves.filter(move => {
        const piece = chessState.board[move.fromRow][move.fromCol];
        const captured = chessState.board[move.toRow][move.toCol];
        if (piece && piece.toLowerCase() === 'k') {
            chessState.board[move.toRow][move.toCol] = piece;
            chessState.board[move.fromRow][move.fromCol] = '';
            const kingPos = { row: move.toRow, col: move.toCol };
            const inCheck = isKingInCheck(kingPos, 'black');
            chessState.board[move.fromRow][move.fromCol] = piece;
            chessState.board[move.toRow][move.toCol] = captured;
            if (inCheck) return false;
        }
        return true;
    });
    
    if (safeMoves.length === 0) return null;
    return safeMoves[Math.floor(Math.random() * safeMoves.length)];
}

function getSmartChessMove() {
    const moves = getAllPossibleMoves('black');
    let bestScore = -Infinity;
    let bestMove = null;
    
    for (const move of moves) {
        const piece = chessState.board[move.fromRow][move.fromCol];
        const captured = chessState.board[move.toRow][move.toCol];
        
        chessState.board[move.toRow][move.toCol] = piece;
        chessState.board[move.fromRow][move.fromCol] = '';
        
        if (piece.toLowerCase() === 'k') {
            const kingPos = { row: move.toRow, col: move.toCol };
            if (isKingInCheck(kingPos, 'black')) {
                chessState.board[move.fromRow][move.fromCol] = piece;
                chessState.board[move.toRow][move.toCol] = captured;
                continue;
            }
        }
        
        let score = 0;
        if (captured) {
            const values = { p: 10, n: 30, b: 30, r: 50, q: 90, k: 900 };
            score = values[captured.toLowerCase()] || 0;
        }
        
        const kingPos = findKing('white');
        if (isKingInCheck(kingPos, 'white')) {
            score += 50;
        }
        
        chessState.board[move.fromRow][move.fromCol] = piece;
        chessState.board[move.toRow][move.toCol] = captured;
        
        if (score > bestScore) {
            bestScore = score;
            bestMove = move;
        }
    }
    
    return bestMove;
}

function getBestChessMove() {
    const moves = getAllPossibleMoves('black');
    if (moves.length === 0) return null;
    
    let bestScore = -Infinity;
    let bestMove = moves[Math.floor(Math.random() * moves.length)];
    
    for (const move of moves) {
        const piece = chessState.board[move.fromRow][move.fromCol];
        const captured = chessState.board[move.toRow][move.toCol];
        
        chessState.board[move.toRow][move.toCol] = piece;
        chessState.board[move.fromRow][move.fromCol] = '';
        
        if (piece.toLowerCase() === 'k') {
            const kingPos = { row: move.toRow, col: move.toCol };
            if (isKingInCheck(kingPos, 'black')) {
                chessState.board[move.fromRow][move.fromCol] = piece;
                chessState.board[move.toRow][move.toCol] = captured;
                continue;
            }
        }
        
        let score = evaluateBoard('black');
        
        if (captured) {
            const values = { p: 10, n: 30, b: 30, r: 50, q: 90, k: 900 };
            score += values[captured.toLowerCase()] || 0;
        }
        
        chessState.board[move.fromRow][move.fromCol] = piece;
        chessState.board[move.toRow][move.toCol] = captured;
        
        if (score >= bestScore) {
            bestScore = score;
            bestMove = move;
        }
    }
    
    return bestMove;
}

function evaluateBoard(color) {
    let score = 0;
    for (let row = 0; row < 8; row++) {
        for (let col = 0; col < 8; col++) {
            const piece = chessState.board[row][col];
            if (!piece) continue;
            
            const pieceColor = piece === piece.toUpperCase() ? 'white' : 'black';
            const pieceType = piece.toLowerCase();
            const isOurPiece = pieceColor === color;
            
            let value = 0;
            let positionBonus = 0;
            
            const tableRow = isOurPiece ? row : 7 - row;
            const tableCol = isOurPiece ? col : 7 - col;
            
            switch (pieceType) {
                case 'p': value = 10; positionBonus = pawnTable[tableRow][tableCol]; break;
                case 'n': value = 30; positionBonus = knightTable[tableRow][tableCol]; break;
                case 'b': value = 30; positionBonus = bishopTable[tableRow][tableCol]; break;
                case 'r': value = 50; positionBonus = rookTable[tableRow][tableCol]; break;
                case 'q': value = 90; break;
                case 'k': value = 900; positionBonus = kingTable[tableRow][tableCol]; break;
            }
            
            score += isOurPiece ? (value + positionBonus) : -(value + positionBonus);
        }
    }
    return score;
}

const pawnTable = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [50, 50, 50, 50, 50, 50, 50, 50],
    [10, 10, 20, 30, 30, 20, 10, 10],
    [5, 5, 10, 25, 25, 10, 5, 5],
    [0, 0, 0, 20, 20, 0, 0, 0],
    [5, -5, -10, 0, 0, -10, -5, 5],
    [5, 10, 10, -20, -20, 10, 10, 5],
    [0, 0, 0, 0, 0, 0, 0, 0]
];

const knightTable = [
    [-50, -40, -30, -30, -30, -30, -40, -50],
    [-40, -20, 0, 0, 0, 0, -20, -40],
    [-30, 0, 10, 15, 15, 10, 0, -30],
    [-30, 5, 15, 20, 20, 15, 5, -30],
    [-30, 0, 15, 20, 20, 15, 0, -30],
    [-30, 5, 10, 15, 15, 10, 5, -30],
    [-40, -20, 0, 5, 5, 0, -20, -40],
    [-50, -40, -30, -30, -30, -30, -40, -50]
];

const bishopTable = [
    [-20, -10, -10, -10, -10, -10, -10, -20],
    [-10, 0, 0, 0, 0, 0, 0, -10],
    [-10, 0, 5, 10, 10, 5, 0, -10],
    [-10, 5, 5, 10, 10, 5, 5, -10],
    [-10, 0, 10, 10, 10, 10, 0, -10],
    [-10, 10, 10, 10, 10, 10, 10, -10],
    [-10, 5, 0, 0, 0, 0, 5, -10],
    [-20, -10, -10, -10, -10, -10, -10, -20]
];

const rookTable = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [5, 10, 10, 10, 10, 10, 10, 5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [0, 0, 0, 5, 5, 0, 0, 0]
];

const kingTable = [
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-20, -30, -30, -40, -40, -30, -30, -20],
    [-10, -20, -20, -20, -20, -20, -20, -10],
    [20, 20, 0, 0, 0, 0, 20, 20],
    [20, 30, 10, 0, 0, 10, 30, 20]
];

function getAllPossibleMoves(color) {
    const moves = [];
    for (let row = 0; row < 8; row++) {
        for (let col = 0; col < 8; col++) {
            const piece = chessState.board[row][col];
            if (!piece) continue;
            const pieceColor = piece === piece.toUpperCase() ? 'white' : 'black';
            if (pieceColor !== color) continue;
            
            const validMoves = getValidMoves(row, col, color);
            moves.push(...validMoves.map(m => ({ fromRow: row, fromCol: col, toRow: m.row, toCol: m.col })));
        }
    }
    return moves;
}

function getValidMoves(row, col, color) {
    const piece = chessState.board[row][col];
    if (!piece) return [];
    
    const pieceType = piece.toLowerCase();
    let moves = [];
    
    switch (pieceType) {
        case 'p': moves = getPawnMoves(row, col, color); break;
        case 'r': moves = getRookMoves(row, col, color); break;
        case 'n': moves = getKnightMoves(row, col, color); break;
        case 'b': moves = getBishopMoves(row, col, color); break;
        case 'q': moves = getRookMoves(row, col, color).concat(getBishopMoves(row, col, color)); break;
        case 'k': moves = getKingMoves(row, col, color); break;
    }
    
    moves = moves.filter(m => {
        if (m.row < 0 || m.row > 7 || m.col < 0 || m.col > 7) return false;
        
        const testPiece = chessState.board[row][col];
        const captured = chessState.board[m.row][m.col];
        
        chessState.board[m.row][m.col] = testPiece;
        chessState.board[row][col] = '';
        
        const kingPos = findKing(color);
        const inCheck = isKingInCheck(kingPos, color);
        
        chessState.board[row][col] = testPiece;
        chessState.board[m.row][m.col] = captured;
        
        return !inCheck;
    });
    
    return moves;
}

function getPawnMoves(row, col, color) {
    const moves = [];
    const direction = color === 'white' ? -1 : 1;
    const startRow = color === 'white' ? 6 : 1;
    
    if (isInBounds(row + direction, col) && !chessState.board[row + direction][col]) {
        moves.push({ row: row + direction, col });
        
        if (row === startRow && !chessState.board[row + 2 * direction][col]) {
            moves.push({ row: row + 2 * direction, col });
        }
    }
    
    for (const dc of [-1, 1]) {
        if (isInBounds(row + direction, col + dc)) {
            const target = chessState.board[row + direction][col + dc];
            if (target) {
                const targetColor = target === target.toUpperCase() ? 'white' : 'black';
                if (targetColor !== color) {
                    moves.push({ row: row + direction, col: col + dc });
                }
            }
        }
    }
    
    return moves;
}

function getRookMoves(row, col, color) {
    const moves = [];
    for (const [dr, dc] of [[0, 1], [0, -1], [1, 0], [-1, 0]]) {
        for (let i = 1; i < 8; i++) {
            const newRow = row + dr * i;
            const newCol = col + dc * i;
            
            if (!isInBounds(newRow, newCol)) break;
            
            const target = chessState.board[newRow][newCol];
            if (!target) {
                moves.push({ row: newRow, col: newCol });
            } else {
                const targetColor = target === target.toUpperCase() ? 'white' : 'black';
                if (targetColor !== color) {
                    moves.push({ row: newRow, col: newCol });
                }
                break;
            }
        }
    }
    return moves;
}

function getBishopMoves(row, col, color) {
    const moves = [];
    for (const [dr, dc] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
        for (let i = 1; i < 8; i++) {
            const newRow = row + dr * i;
            const newCol = col + dc * i;
            
            if (!isInBounds(newRow, newCol)) break;
            
            const target = chessState.board[newRow][newCol];
            if (!target) {
                moves.push({ row: newRow, col: newCol });
            } else {
                const targetColor = target === target.toUpperCase() ? 'white' : 'black';
                if (targetColor !== color) {
                    moves.push({ row: newRow, col: newCol });
                }
                break;
            }
        }
    }
    return moves;
}

function getKnightMoves(row, col, color) {
    const moves = [];
    const offsets = [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]];
    
    for (const [dr, dc] of offsets) {
        const newRow = row + dr;
        const newCol = col + dc;
        
        if (!isInBounds(newRow, newCol)) continue;
        
        const target = chessState.board[newRow][newCol];
        if (!target) {
            moves.push({ row: newRow, col: newCol });
        } else {
            const targetColor = target === target.toUpperCase() ? 'white' : 'black';
            if (targetColor !== color) {
                moves.push({ row: newRow, col: newCol });
            }
        }
    }
    
    return moves;
}

function getKingMoves(row, col, color) {
    const moves = [];
    const offsets = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]];
    
    for (const [dr, dc] of offsets) {
        const newRow = row + dr;
        const newCol = col + dc;
        
        if (!isInBounds(newRow, newCol)) continue;
        
        const target = chessState.board[newRow][newCol];
        if (!target) {
            moves.push({ row: newRow, col: newCol });
        } else {
            const targetColor = target === target.toUpperCase() ? 'white' : 'black';
            if (targetColor !== color) {
                moves.push({ row: newRow, col: newCol });
            }
        }
    }
    
    return moves;
}

function isInBounds(row, col) {
    return row >= 0 && row < 8 && col >= 0 && col < 8;
}

function findKing(color) {
    const king = color === 'white' ? 'K' : 'k';
    for (let row = 0; row < 8; row++) {
        for (let col = 0; col < 8; col++) {
            if (chessState.board[row][col] === king) {
                return { row, col };
            }
        }
    }
    return null;
}

function isKingInCheck(kingPos, color) {
    if (!kingPos) return false;
    
    const opponent = color === 'white' ? 'black' : 'white';
    
    const pawnAttackRow = color === 'white' ? kingPos.row - 1 : kingPos.row + 1;
    
    for (const dc of [-1, 1]) {
        const pawnRow = pawnAttackRow;
        const pawnCol = kingPos.col + dc;
        if (isInBounds(pawnRow, pawnCol)) {
            const piece = chessState.board[pawnRow][pawnCol];
            if (piece) {
                const pieceColor = piece === piece.toUpperCase() ? 'white' : 'black';
                if (pieceColor === opponent && piece.toLowerCase() === 'p') {
                    return true;
                }
            }
        }
    }
    
    for (let row = 0; row < 8; row++) {
        for (let col = 0; col < 8; col++) {
            const piece = chessState.board[row][col];
            if (!piece) continue;
            
            const pieceColor = piece === piece.toUpperCase() ? 'white' : 'black';
            if (pieceColor !== opponent) continue;
            
            const pieceType = piece.toLowerCase();
            let attacks = [];
            
            if (pieceType === 'r') {
                attacks = getRookMoves(row, col, opponent);
            } else if (pieceType === 'b') {
                attacks = getBishopMoves(row, col, opponent);
            } else if (pieceType === 'q') {
                attacks = getRookMoves(row, col, opponent).concat(getBishopMoves(row, col, opponent));
            } else if (pieceType === 'n') {
                attacks = getKnightMoves(row, col, opponent);
            } else if (pieceType === 'k') {
                attacks = getKingMoves(row, col, opponent);
            }
            
            if (attacks.some(m => m.row === kingPos.row && m.col === kingPos.col)) {
                return true;
            }
        }
    }
    
    return false;
}

function isCheckmate(color) {
    const moves = getAllPossibleMoves(color);
    if (moves.length > 0) return false;
    
    const kingPos = findKing(color);
    return isKingInCheck(kingPos, color);
}

function isStalemate(color) {
    const moves = getAllPossibleMoves(color);
    if (moves.length > 0) return false;
    
    const kingPos = findKing(color);
    return !isKingInCheck(kingPos, color);
}

function saveChessGame() {
    const saveData = {
        board: chessState.board,
        currentPlayer: chessState.currentPlayer,
        mode: chessState.mode,
        difficulty: chessState.difficulty,
        castlingRights: chessState.castlingRights,
        enPassantTarget: chessState.enPassantTarget,
        timestamp: Date.now()
    };
    saveToFile('chessSave.txt', JSON.stringify(saveData));
}

function exitChess(save) {
    if (save) {
        saveChessGame();
    } else {
        localStorage.removeItem('chessSave');
    }
    chessState.selectedCell = null;
    showScreen('select');
}

function chessPlayAgain() {
    chessState.isNewGame = true;
    localStorage.removeItem('chessSave');
    if (chessState.mode === 'single') {
        showScreen('chess-difficulty');
    } else {
        startChessGame();
    }
}

document.getElementById('backToSelectChess').addEventListener('click', () => showScreen('select'));
document.getElementById('backToChessLoad').addEventListener('click', showChessLoad);
document.getElementById('backToChessModes').addEventListener('click', showChessModes);
document.getElementById('chessNewGame').addEventListener('click', () => { chessState.isNewGame = true; showChessModes(); });
document.getElementById('chessContinue').addEventListener('click', startChessGame);
document.getElementById('chessExitBtn').addEventListener('click', () => {
    if (confirm('Exit will discard your progress. Are you sure?')) {
        exitChess(false);
    }
});
document.getElementById('chessSaveExit').addEventListener('click', () => exitChess(true));
document.getElementById('chessPlayAgain').addEventListener('click', () => {
    if (redirectTimer) clearTimeout(redirectTimer);
    chessPlayAgain();
});
document.getElementById('chessMainMenu').addEventListener('click', () => {
    if (redirectTimer) clearTimeout(redirectTimer);
    chessState.selectedCell = null;
    chessState.isNewGame = false;
    showScreen('menu');
});

document.querySelectorAll('#chess-modes .mode-btn').forEach(btn => {
    btn.addEventListener('click', () => selectChessMode(btn.dataset.mode));
});

document.addEventListener('DOMContentLoaded', init);

