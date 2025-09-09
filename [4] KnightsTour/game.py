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
	# Create the initial population
	population = Population(population_size)
	while True:
		# Check the validity of the current population
		population.check_population()
		# Evaluate the current generation and get the best knight with its fitness value
		maxFit, _ = population.evaluate()
		print(f"(Generation #{population.generation}) -> {maxFit}")
		if maxFit == 64:
			break
		# Generate the new population
		population.create_new_generation()

	# Create the user interface to display the solution
	maxFit, bestKnight = population.evaluate()
	path = bestKnight.path
	x, y = None, None
	count = 1
	visited = []

	# Initialize Pygame
	pygame.init()

	# Constants
	SQUARE_SIZE = 64
	WIDTH, HEIGHT = 10 * SQUARE_SIZE, 10 * SQUARE_SIZE
	SCREEN_SIZE = (WIDTH, HEIGHT)
	FONT_SIZE = 36
	FONT_SMALL_SIZE = 24

	# COLORS
	BACKGROUND = (238, 238, 212)
	WHITE = (237, 238, 209)
	GREEN = (119, 153, 82)
	VISITED_WHITE = (213, 217, 140)
	VISITED_GREEN =  (152, 176, 76)
	TEXT_COLOR = (69, 86, 50)

	# Initialize the screen
	screen = pygame.display.set_mode(SCREEN_SIZE)
	pygame.display.set_caption("Chess Board")

	# Load knight image
	knight_image = pygame.image.load("./assets/knight.png")

	# Aydui
	tick_sound = pygame.mixer.Sound("./audio/normal-hitnormal.ogg")
	pygame.mixer.init()
	pygame.mixer.set_num_channels(1)

	# Initialize font
	font = pygame.font.Font(None, FONT_SIZE)
	font_small = pygame.font.Font(None, FONT_SMALL_SIZE)
	
	# Main game loop
	running = True
	while running:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False

		if (len(path) > 0 and maxFit > 0):
			x, y = path.pop(0)
			visited.append((x,y))
			maxFit -= 1
			if (len(visited) > 1):
				tick_sound.play()

		# Draw the chessboard
		screen.fill(BACKGROUND)

		for i in range(8):
			x = (i + 1) * SQUARE_SIZE + SQUARE_SIZE / 2
			y = SQUARE_SIZE / 2
			text = font_small.render(str(i+1), True, TEXT_COLOR)
			text_rect = text.get_rect(center=(x, y))
			screen.blit(text, text_rect)
			text_rect = text.get_rect(center=(y, x))
			screen.blit(text, text_rect)
			y = SQUARE_SIZE * 9 + SQUARE_SIZE / 2
			text_rect = text.get_rect(center=(x, y))
			screen.blit(text, text_rect)
			text_rect = text.get_rect(center=(y, x))
			screen.blit(text, text_rect)

		for row in range(8):
			for col in range(8):
				if (col, row) in visited:
					color = VISITED_WHITE if (row + col) % 2 == 0 else VISITED_GREEN
				else:
					color = WHITE if (row + col) % 2 == 0 else GREEN
				pygame.draw.rect(screen, color, ((col + 1) * SQUARE_SIZE, (row + 1) * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

		pygame.draw.rect(screen, TEXT_COLOR, (SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE*8, SQUARE_SIZE*8), 2)

		# Render and display the number in the middle of the screen
		count = 1
		for visit in visited:
			x, y = visit
			x = SQUARE_SIZE + x * SQUARE_SIZE + SQUARE_SIZE / 2
			y = SQUARE_SIZE + y * SQUARE_SIZE + SQUARE_SIZE / 2
			text = font.render(str(count), True, TEXT_COLOR)
			text_rect = text.get_rect(center=(x, y))
			screen.blit(text, text_rect)
			count += 1


		screen.blit(knight_image, ((visited[-1][0] + 1) * SQUARE_SIZE, (visited[-1][1] + 1) * SQUARE_SIZE))

		pygame.display.flip()
		pygame.time.delay(300)


	# Quit Pygame
	pygame.quit()

if __name__ == '__main__':
	main()