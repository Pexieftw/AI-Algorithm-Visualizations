import random

MUTATION_RATE = 0.01

class Chromosome:
    def __init__(self, genes=None):
        self.genes = [random.randint(1, 8) for _ in range(63)] if genes is None else genes

    def crossover(self, partner):
        crossover_point = random.randint(0, len(self.genes) - 1)
        child_genes1 = self.genes[:crossover_point] + partner.genes[crossover_point:]
        child_genes2 = partner.genes[:crossover_point] + self.genes[crossover_point:]
        
        return Chromosome(child_genes1), Chromosome(child_genes2)

    def mutation(self):
        for i in range(len(self.genes)):
            if random.random() < MUTATION_RATE:
                self.genes[i] = random.randint(1, 8)