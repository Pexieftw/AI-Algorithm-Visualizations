import math
import time
from copy import deepcopy
import random
from .connectFourBoard import ConnectFourBoard
from .MCTS import MCTS
class Play:
	def __init__(self, board, player):
		self.connect_four_board = ConnectFourBoard(board, player)

	def humanTurn(self):
		self.connect_four_board.drawBoard()
		valid = False
		while not valid:
			move = int(input(f"Enter one of the following moves {', '.join(map(str, self.connect_four_board.getPossibleMoves()))}: \n"))
			if move in self.connect_four_board.getPossibleMoves():
				self.connect_four_board.makeMove(move)
				valid = True
			else:
				print("Invalid move. Try again.")

	def computerTurn(self, currentPlayer, strategy=1, heuristic=2):
		move = None
		if (strategy == 1): # Minimax Alpha Beta Pruning
			move, score = self.minimaxAlphaBetaPruning(deepcopy(self.connect_four_board), currentPlayer, 5, -math.inf, math.inf, heuristic)
			print(f"Move: {move} Score: {score}")
		else: # Monte Carlo
			move = self.monteCarlo(deepcopy(self.connect_four_board), 4)

		if move is None:
			move = random.choice(self.connect_four_board.getPossibleMoves())
			
		self.connect_four_board.makeMove(move)
		print(f"Player: {currentPlayer} - Chosen move: {move}")


	def playGame(self):
		while not self.connect_four_board.gameOver():
			self.humanTurn()
			if self.connect_four_board.gameOver():
				break
			self.computerTurn()
		self.connect_four_board.drawBoard()

	'''
		def minimaxAlphaBetaPruning(self, node, player, depth=5, alpha=-math.inf, beta=math.inf, heuristic=2):
			print(depth)
			if depth == 0 or node.gameOver():
				return node.heuristicEval() if heuristic == 1 else node.heuristicEval2()

			if player == 1:
				for move in node.getPossibleMoves():
					child = deepcopy(node)
					node.children.append(child)

					child.move = move
					child.makeMove(move)

					child.h = self.minimaxAlphaBetaPruning(child, 2, depth - 1, alpha, beta, heuristic)

					alpha = max(alpha, child.h)

					if alpha >= beta:
						break

				node.h = alpha

			else:
				for move in node.getPossibleMoves():
					child = deepcopy(node)
					node.children.append(child)

					child.move = move
					child.makeMove(move)

					child.h = self.minimaxAlphaBetaPruning(child, 1, depth - 1, alpha, beta, heuristic)

					beta = min(beta, child.h)

					if beta <= alpha:
						break

				node.h = beta

			return node.h

	'''
	def minimaxAlphaBetaPruning(self, node, player, depth=5, alpha=-math.inf, beta=math.inf, heuristic=2):
		if depth == 0 or node.gameOver():
			node.h = node.heuristicEval() if heuristic == 1 else node.heuristicEval2()
			return node.move, node.h

		bestMove = None

		if player == 1:
			node.h = -math.inf
			for move in node.getPossibleMoves():
				child = deepcopy(node)
				child.makeMove(move)
				child.move = move
				_, childScore = self.minimaxAlphaBetaPruning(child, 2, depth - 1, alpha, beta, heuristic)

				if childScore > node.h:
					node.h = childScore
					bestMove = move

				if node.h >= beta:
					return bestMove, childScore

				alpha = max(alpha, childScore)

		else:
			node.h = math.inf

			for move in node.getPossibleMoves():
				child = deepcopy(node)
				child.makeMove(move)
				child.move = move
				_, childScore = self.minimaxAlphaBetaPruning(child, 1, depth - 1, alpha, beta, heuristic)

				if childScore < node.h:
					node.h = childScore
					bestMove = move

				if node.h <= alpha:
					return bestMove, childScore

				beta = min(beta, childScore)

		return bestMove, node.h
		
	def monteCarlo(self, state, time_limit):
		mcts = MCTS(state)

		start_time = time.process_time()
		simulations = 0
		while time.process_time() - start_time < time_limit:
			node, state = mcts.select()
			result = mcts.roll_out(state)
			mcts.back_propagate(node, state.getCurrentPlayer(), result)
			simulations += 1

		print(f"Executed {simulations} simulations in {time_limit} seconds")
		for key, child in mcts.root.children.items():
			print(key, child.N, child.Q)

		move = mcts.best_move()
		return move