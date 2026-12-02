import random

random.seed(42)
N, generations = 20, 50
Pc, Pm = 0.8, 0.1
low, high = -5, 5

# Simplified numeric genotype: two encoded real-valued genes.
def express(chromosome):
    x, y = chromosome
    return x, y

def fitness(chromosome):
    x, y = express(chromosome)
    return x*x + y*y

population = [[random.uniform(low, high) for _ in range(2)]
              for _ in range(N)]
best = min(population, key=fitness)[:]

for generation in range(generations):
    # Selection, crossover, mutation, expression and evaluation.
    weights = [1 / (1 + fitness(c)) for c in population]
    offspring = [best[:]]
    while len(offspring) < N:
        p1, p2 = random.choices(population, weights, k=2)
        if random.random() < Pc:
            child = [p1[0], p2[1]]
        else:
            child = p1[:]
        for i in range(2):
            if random.random() < Pm:
                child[i] += random.gauss(0, 0.2)
            child[i] = max(low, min(high, child[i]))
        offspring.append(child)
    population = offspring
    best = min(population, key=fitness)[:]

x, y = express(best)
print('Population size:', N)
print('Number of generations:', generations)
print('Crossover rate:', Pc, '| Mutation rate:', Pm)
print('Best solution: x =', format(x, '.8f'))
print('               y =', format(y, '.8f'))
print('Minimum fitness value:', format(fitness(best), '.10g'))
