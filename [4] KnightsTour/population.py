import random
import pygame
from knight import Knight

class Population:
	def __init__(self, population_size):
		self.population_size = population_size
		self.generation = 1
		self.knights = [Knight() for _ in range(self.population_size)]


	def check_population(self):
		for knight in self.knights:
			knight.check_moves()

	def evaluate(self):
		for knight in self.knights:
			knight.evaluate_fitness()
			
		best_knight = max(self.knights, key=lambda knight: knight.fitness)
		return best_knight.fitness, best_knight

	def tournament_selection(self, size=3):
		tournament_sample = random.sample(self.knights, size)
		winner1 = max(tournament_sample, key=lambda knight: knight.fitness)
		tournament_sample.remove(winner1)
		winner2 = max(tournament_sample, key=lambda knight: knight.fitness)
		return winner1, winner2

	def create_new_generation(self):
		new_generation = []
		for _ in range(self.population_size // 2):
			parent1, parent2 = self.tournament_selection()
			offspring1, offspring2  = parent1.chromosome.crossover(parent2.chromosome)

			offspring1.mutation()
			offspring2.mutation()

			knight1 = Knight(chromosome=offspring1)
			knight2 = Knight(chromosome=offspring2)

			new_generation.extend([knight1, knight2])
			
		self.knights = new_generation
		self.generation += 1

def main():
	population_size = 50
	population = Population(population_size)
	while True:
		population.check_population()
		maxFit, _ = population.evaluate()
		print(f"Gen : {population.generation}, Fitness : {maxFit}")
		if maxFit == 64:
			break
		population.create_new_generation()

if __name__ == '__main__':
	main()