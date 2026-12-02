import random

random.seed(42)
N, G = 30, 100
Pc, Pm = 0.8, 0.1
low, high = -10, 10

def fitness(x):
    return x ** 2

population = [random.uniform(low, high) for _ in range(N)]
best = min(population, key=fitness)

for generation in range(G):
    # Roulette wheel: smaller objective gets larger weight.
    weights = [1 / (1 + fitness(x)) for x in population]
    offspring = [best]  # retain the best chromosome
    while len(offspring) < N:
        p1, p2 = random.choices(population, weights, k=2)
        if random.random() < Pc:
            a = random.random()
            child = a * p1 + (1 - a) * p2
        else:
            child = p1
        if random.random() < Pm:
            child += random.gauss(0, 0.1)
        offspring.append(max(low, min(high, child)))
    population = offspring
    best = min(population, key=fitness)

print('Population size:', N)
print('Generations:', G)
print('Best solution:', format(best, '.8f'))
print('Minimum fitness:', format(fitness(best), '.10g'))
