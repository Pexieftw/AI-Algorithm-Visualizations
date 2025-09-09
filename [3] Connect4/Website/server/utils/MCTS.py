import random
import time
import math
from copy import deepcopy

import random
from .connectFourBoard import ConnectFourBoard

class Node:
	def __init__(self, move, parent):
		self.move = move
		self.parent = parent
		self.N = 0
		self.Q = 0
		self.children = {}

	def add_children(self, children):
		for child in children:
			self.children[child.move] = child

	def UCT(self):
		if self.N == 0:
			return math.inf
		else:
			return self.Q / self.N + math.sqrt(2) * math.sqrt(math.log(self.parent.N) / self.N)

class MCTS:
	def __init__(self, state=ConnectFourBoard()):
		self.root_state = deepcopy(state)
		self.root = Node(None, None)
		self.simulations = 0

	def select(self):
		node = self.root
		state = deepcopy(self.root_state)

		while len(node.children) != 0:
			children = node.children.values()
			max_value = max(children, key=lambda n: n.UCT()).UCT()
			max_nodes = [n for n in children if n.UCT() == max_value]

			node = random.choice(max_nodes)
			state.makeMove(node.move)

			if node.N == 0:
				return node, state

		if self.expand(node, state):
			node = random.choice(list(node.children.values()))
			state.makeMove(node.move)

		return node, state

	def expand(self, parent, state):
		if state.gameOver():
			return False

		children = [Node(move, parent) for move in state.getPossibleMoves()]
		parent.add_children(children)

		return True

	def roll_out(self, state):
		while not state.gameOver():
			state.makeMove(random.choice(state.getPossibleMoves()))

		#return if its a win, loss or tie
		if state.win(1): 
			return 1
		elif state.win(2):
			return 2 
		else:
			return 0

	def back_propagate(self, node, turn, result):
		reward = None
		if result == 0:
			reward = 0
		else:
			reward = 0 if result == turn else 1

		while node is not None:
			node.N += 1
			node.Q += reward
			node = node.parent
			if result == 0:
				reward = 0
			else:
				reward = 1 - reward

	def best_move(self):
		if self.root_state.gameOver():
			return None

		max_value = max(self.root.children.values(), key=lambda n: n.N).N
		max_nodes = [n for n in self.root.children.values() if n.N == max_value]
		best_child = random.choice(max_nodes)

		return best_child.move