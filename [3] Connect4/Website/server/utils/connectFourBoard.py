from math import inf
import time
from copy import deepcopy

class ConnectFourBoard:
	def __init__(self, board=None, player=1):
		self.rows = 6
		self.cols = 7
		self.board = [[0] * self.cols for _ in range(self.rows)] if board is None else board
		self.h = None
		self.move = None
		self.children = []
		self.available_columns = [col for col in range(self.cols) if self.board[0][col] == 0]
		self.player = player

	def drawBoard(self):
		str = ""
		for i in range(self.rows):
			for j in range(self.cols):
				str += f" [{self.board[i][j] if self.board[i][j] != 0 else ' '}] "
			str += "\n"
		print(str)

	def getPossibleMoves(self):
		return self.available_columns
		
	def makeMove(self, col):
		for row in range(self.rows - 1, -1, -1):
			if self.board[row][col] == 0:
				self.board[row][col] = self.player
				self.player = 3 - self.player
				if row == 0:
					self.available_columns.remove(col)
				break
				
	def check_line(self, line):
		for i in range(len(line) - 3):
			if all(cell == line[i] for cell in line[i:i+4]):
				return True
		return False


	def check_horizontal(self, piece):
		for row in range(self.rows):
			for col in range(self.cols - 3):
				if all(self.board[row][col + i] == piece for i in range(4)):
					return True
		return False

	def check_vertical(self, piece):
		for row in range(self.rows - 3):
			for col in range(self.cols):
				if all(self.board[row + i][col] == piece for i in range(4)):
					return True
		return False

	def check_diagonal(self, piece):
		for row in range(self.rows - 3):
			for col in range(self.cols - 3):
				if all(self.board[row + i][col + i] == piece for i in range(4)):
					return True

		for row in range(3, self.rows):
			for col in range(self.cols - 3):
				if all(self.board[row - i][col + i] == piece for i in range(4)):
					return True
		return False

	def win(self, piece):
		return (
			self.check_horizontal(piece) or
			self.check_vertical(piece) or
			self.check_diagonal(piece)
		)

	def gameOver(self):
		return self.win(1) or self.win(2) or not any(0 in row for row in self.board)

	def heuristicEval(self):
		if self.win(1):
			return inf
		if self.win(2):
			return -inf

		def countPotential(player):
			n = 4

			count_2_to_3 = 0  # Number of 2 in a row that can become 3
			count_3_to_4 = 0  # Number of 3 in a row that can become 4

			for row in range(self.rows):
				for col in range(self.cols - n + 1):
					current_config = [self.board[row][col + i] for i in range(n)]

					# Count configurations that can become 3 in a row for player 1
					if current_config.count(player) == n - 1 and current_config.count(0) == 1:
						count_3_to_4 += 1

					# Count configurations that can become 4 in a row for player 1
					if current_config.count(player) == n - 2 and current_config.count(0) == 2:
						count_2_to_3 += 1

			for row in range(self.rows - n + 1):
				for col in range(self.cols):
					current_config = [self.board[row + i][col] for i in range(n)]

					# Count configurations that can become 3 in a row for player 1
					if current_config.count(player) == n - 1 and current_config.count(0) == 1:
						count_3_to_4 += 1

					# Count configurations that can become 4 in a row for player 1
					if current_config.count(player) == n - 2 and current_config.count(0) == 2:
						count_2_to_3 += 1

			for row in range(self.rows - n + 1):
				for col in range(self.cols - n + 1):
					current_config = [self.board[row + i][col + i] for i in range(n)]

					# Count configurations that can become 3 in a row for player 1
					if current_config.count(player) == n - 1 and current_config.count(0) == 1:
						count_3_to_4 += 1

					# Count configurations that can become 4 in a row for player 1
					if current_config.count(player) == n - 2 and current_config.count(0) == 2:
						count_2_to_3 += 1

			for row in range(n - 1, self.rows):
				for col in range(self.cols - n + 1):
					current_config = [self.board[row - i][col + i] for i in range(n)]

					# Count configurations that can become 3 in a row for player 1
					if current_config.count(player) == n - 1 and current_config.count(0) == 1:
						count_3_to_4 += 1

					# Count configurations that can become 4 in a row for player 1
					if current_config.count(player) == n - 2 and current_config.count(0) == 2:
						count_2_to_3 += 1

			return count_2_to_3, count_3_to_4

		max_player_2_to_3, max_player_3_to_4 = countPotential(1) 
		min_player_2_to_3, min_player_3_to_4 = countPotential(2) 
		
		return 10 * max_player_3_to_4 + max_player_2_to_3 - 10 * min_player_3_to_4 - min_player_2_to_3


	def heuristicEval2(self):
		if self.win(1):
			return  inf
		if self.win(2):
			return -inf

		def calculateCount(val):
			count = 0
			for row in range(self.rows):
				for col in range(self.cols - 3):
					if all((self.board[row][col + i] == val or self.board[row][col + i] == 0) for i in range(4)):
						count += 10

			for row in range(self.rows - 3):
				for col in range(self.cols):
					if all((self.board[row + i][col] == val or self.board[row + i][col] == 0) for i in range(4)):
						count += 1

			for row in range(self.rows - 3):
				for col in range(self.cols - 3):
					if all((self.board[row + i][col + i] == val or self.board[row + i][col + i] == 0) for i in range(4)):
						count += 1

			for row in range(3, self.rows):
				for col in range(self.cols - 3):
					if all((self.board[row - i][col + i] == val or self.board[row - i][col + i] == 0) for i in range(4)):
						count += 1

			return count

		return calculateCount(1) - calculateCount(2)

	def getCurrentPlayer(self):
		return self.player