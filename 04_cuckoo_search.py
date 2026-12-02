import math
import random

random.seed(42)
n, iterations, dim = 10, 50, 2
pa, low, high = 0.25, -5, 5

def fitness(x):
    return sum(v * v for v in x)

def levy_flight(beta=1.5):
    a = math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
    b = math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2)
    sigma = (a / b) ** (1 / beta)
    u, v = random.gauss(0, sigma), random.gauss(0, 1)
    return u / max(abs(v), 1e-12) ** (1 / beta)

def new_nest():
    return [random.uniform(low, high) for _ in range(dim)]

nests = [new_nest() for _ in range(n)]
best = min(nests, key=fitness)[:]
history = [fitness(best)]
for t in range(iterations):
    for i in range(n):
        trial = [max(low, min(high, x + 0.1 * levy_flight()))
                 for x in nests[i]]
        j = random.randrange(n)
        if fitness(trial) < fitness(nests[j]):
            nests[j] = trial
    # Abandon the worst fraction of nests.
    nests.sort(key=fitness)
    for i in range(n - int(pa * n), n):
        nests[i] = new_nest()
    candidate = min(nests, key=fitness)
    if fitness(candidate) < fitness(best):
        best = candidate[:]
    history.append(fitness(best))

print('Number of nests:', n)
print('Iterations:', iterations)
print('Best solution:', [round(v, 8) for v in best])
print('Best fitness:', format(fitness(best), '.10g'))

# Plot the best fitness after each iteration.
import matplotlib.pyplot as plt
plt.semilogy(range(iterations + 1), history)
plt.xlabel("Iteration")
plt.ylabel("Best fitness")
plt.title("Cuckoo Search convergence")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("cuckoo_convergence.png", dpi=180)
