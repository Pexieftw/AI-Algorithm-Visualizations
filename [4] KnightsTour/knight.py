import random
from chromosome import Chromosome
from util import MOVEMENTS_DICT, movements

class Knight:
    def __init__(self, chromosome=None):
        self.position = (0, 0)
        self.chromosome = Chromosome() if chromosome is None else chromosome
        self.path = [self.position]
        self.fitness = 0

    def move_forward(self, direction):
        current_move = movements[direction - 1]
        move_x, move_y = MOVEMENTS_DICT[current_move]
        x, y = self.position
        new_position = (x + move_x, y + move_y)
        self.position = new_position

    def move_backward(self, direction):
        current_move = movements[direction - 1]
        move_x, move_y = MOVEMENTS_DICT[current_move]
        x, y = self.position
        new_position = (x - move_x, y - move_y)
        self.position = new_position

    def check_moves(self):
        step = random.choice([-1, 1])
        
        for direction in self.chromosome.genes:
            self.move_forward(direction)
            if self.is_valid_move(self.position, self.path):
                self.path.append(self.position)
            else:
                self.move_backward(direction)
                new_direction = direction % 8 + 1 if step == 1 else (direction - 2) % 8 + 1
                self.move_forward(new_direction)

                while not self.is_valid_move(self.position, self.path) and (new_direction != direction):
                    self.move_backward(new_direction)
                    new_direction = new_direction % 8 + 1 if step == 1 else (new_direction - 2) % 8 + 1
                    self.move_forward(new_direction)

                self.path.append(self.position)

    def is_valid_move(self, position, path):
        x, y = position
        return 0 <= x < 8 and 0 <= y < 8 and position not in path

    def evaluate_fitness(self):
        path = []
        for position in self.path:
            if not self.is_valid_move(position, path):
                break
            path.append(position)
        self.fitness = len(path)

