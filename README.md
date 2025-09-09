# Projects Collection

This repository contains four different projects, each in its own folder. Below is a brief overview of each:

1. **Rush Hour Puzzle (Vehicle Movement Game)**  
   A Pygame simulation of the classic Rush Hour puzzle, where the goal is to move the red car (`X`) out of the grid by shifting other vehicles around. Includes A* search with multiple heuristics, BFS, and a set of puzzle files to test against.  

2. **Minimax & Alpha-Beta Pruning Visualizer**  
   A Pygame visualization of the Minimax algorithm and its optimization, Alpha-Beta Pruning. It builds a binary game tree, animates the search process, shows nodes being explored, highlights the chosen best path in red, and displays alpha/beta values at nodes. Helps illustrate how pruning reduces the number of explored states compared to plain minimax.  

3. **Client-Server Game (Flask + SocketIO)**  
   A client-server application demonstrating real-time communication between a Python backend and a Node.js frontend. The server is built with Flask, Flask-SocketIO, and CORS, while the client uses Node.js. Together, they provide a simple interactive game environment over WebSockets.  

4. **Knight’s Tour with Genetic Algorithm**  
   A solver for the Knight’s Tour problem, where a knight must visit all 64 squares of a chessboard exactly once. Instead of brute force, this project applies a Genetic Algorithm (GA) with selection, crossover, mutation, and fitness evaluation to evolve solutions. Includes a CLI mode (prints generations and fitness values) and a Pygame visualization mode that animates the knight’s moves across the board.  


---

# Project 1 – Rush Hour Puzzle

## Purpose
This project implements and visualizes the **Rush Hour puzzle**, where the objective is to move the red car (`X`) out of a grid by sliding other vehicles around. It includes both a solver (using **Breadth-First Search** and **A\*** with heuristics) and a Pygame-based simulation to animate the solution.

## Key Heuristics
The A* solver supports multiple heuristics:
- **Heuristic 1 (distance to exit):** Counts how many spaces the red car must move before it reaches the exit. This gives a lower bound on the number of moves.  
- **Heuristic 2 (blocking vehicles):** Builds on Heuristic 1 by also counting how many vehicles are blocking the red car’s path, making the estimate more realistic and informed.  

## Main Files
- `rushHourPuzzle.py` — Defines the puzzle board, vehicles, and valid moves.  
- `node.py` — Search node implementation with heuristics.  
- `search.py` — Contains BFS and A* search implementations.  
- `game.py` — Pygame simulation that animates the solution path.  
- `puzzles/` — A folder with CSV puzzle definitions.  

## How to Run
1. Install Python 3.  
2. Install dependencies:  
   ```bash
    pip install pygame
   ```
3. Run:  
   ```bash
    python game.py
   ```

---

# Project 2 – Minimax & Alpha-Beta Pruning Visualizer

## Purpose
This project implements **Minimax** and **Alpha-Beta Pruning** algorithms and animates their execution on a binary tree using Pygame. The visualization highlights:

- Nodes as they are explored  
- Best path selection in red  
- Alpha and beta values displayed at nodes (in alpha-beta pruning)  
- The difference in explored nodes between plain minimax and alpha-beta pruning  

This makes it easier to understand how pruning reduces the number of explored states compared to plain minimax.

## Main Files
- `minmax.py` — Contains classes and logic for the standard minimax algorithm and its visualization.  
- `alphabeta.py` — Contains classes and logic for minimax with alpha-beta pruning, including updates to alpha and beta values during the search.  
- `utility.py` — Helper functions such as `getParent`.  

## How to Run
1. Install Python 3.  
2. Install dependencies:  
   ```bash
    pip install pygame
   ```
3. Run:  
   ```bash
    python minmax.py
    python alphabeta.py
   ```

---

# Project 3 – Connect 4 with AI Bots

## Overview
This project implements **Connect 4** with:
- A **React (Vite)** client for the user interface.
- A **Flask-SocketIO** backend for game logic.
- Two AI strategies: **Minimax (α–β pruning)** and **Monte Carlo Tree Search (MCTS)**.

You can play **Player vs Bot**, or watch **Bot vs Bot** matches.

---

## AI Strategies

### Minimax (α–β)
- Searches up to **5 moves ahead (depth = 5 ply)**.
- Stops if depth = 0 or if the game is over (win/draw).
- Uses **alpha–beta pruning** to cut off branches that cannot change the result.
- Evaluates positions with `heuristicEval2`, which rewards open lines of 4 for the maximizing player.

### Monte Carlo Tree Search (MCTS)
- Runs simulations for a **time budget (~4 seconds)**.
- Loop: **Selection (UCT)** → **Expansion** → **Random Rollouts** → **Backpropagation**.
- Does not use heuristics; relies on random rollouts to estimate move strength.
- The more simulations it runs, the stronger the move selection.

---

## Roles in the Game
- **Player 1 → MCTS**
- **Player 2 → Minimax (α–β, depth 5, heuristic #2)**

Modes:
- **Player vs Bot**: You play as Player 1.
- **Bot vs Bot**: Player 1 (MCTS) vs Player 2 (Minimax).



## Event Flow
1. Client emits `update_board` with current board + player.
2. Server computes the move (MCTS if Player 1, Minimax if Player 2).
3. Server emits `update_board` with the updated board state.
4. Client updates display and switches turns.


## Main Files
- `server.py` — Flask server with Socket.IO support.  
- `client/` — Frontend (Node.js + npm).  

## Dependencies
- **Server (Python):**
  - Flask  
  - Flask-SocketIO  
  - Flask-CORS  
- **Client (JavaScript):**
  - Node.js and npm  

## How to Run
1. Install Python 3.  
2. Install dependencies:  
   ```bash
    pip install flask flask-socketio flask-cors
   ```
3. Run:  
   ```bash
    cd Website/client
    npm run dev
    cd Website/server
    python server.py
   ```

---


# Project 4 – Knight’s Tour with Genetic Algorithm

## Purpose
This project tackles the **Knight’s Tour problem** — moving a knight so that it visits every square of a chessboard exactly once. Instead of using traditional backtracking, this implementation applies a **Genetic Algorithm (GA)** to evolve solutions.  

Two modes are included:
- **Population (CLI mode):** Runs the GA in the terminal, showing generations and fitness values.  
- **Game (Pygame mode):** Visualizes the knight’s moves on a chessboard with animations and sounds.  

## Core Idea
- Each knight is represented by a **chromosome** (a sequence of moves).  
- **Fitness** = number of valid unique squares visited.  
- **Selection:** Tournament selection chooses parents.  
- **Crossover:** Combines parent chromosomes to create new knights.  
- **Mutation:** Randomly alters genes to introduce diversity.  
- Generations evolve until a knight successfully visits all 64 squares.  

## Main Files
- `chromosome.py` — Defines the chromosome representation, crossover, and mutation.  
- `knight.py` — Encodes knight behavior, movement validation, and fitness evaluation.  
- `util.py` — Contains the knight’s movement dictionary.  
- `population.py` — Manages the population, selection, crossover, and new generation creation, can be ran seperately in cmd.  
- `game.py` — Pygame visualization of the knight’s tour.  

## How to Run
1. Install Python 3.  
2. Install dependencies:  
   ```bash
    pip install pygame
   ```
3. Run:  
   ```bash
    python population.py
    python game.py
   ```

