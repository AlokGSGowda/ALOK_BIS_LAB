# Bio Inspired Systems (23CS5BSBIS)

Seven Python lab experiments based on the observation book.

| No. | Experiment | Python program |
|---|---|---|
| 1 | Genetic Algorithm | [01_genetic_algorithm.py](01_genetic_algorithm.py) |
| 2 | Particle Swarm Optimization | [02_particle_swarm.py](02_particle_swarm.py) |
| 3 | Ant Colony Optimization | [03_ant_colony.py](03_ant_colony.py) |
| 4 | Cuckoo Search | [04_cuckoo_search.py](04_cuckoo_search.py) |
| 5 | Grey Wolf Optimizer | [05_grey_wolf.py](05_grey_wolf.py) |
| 6 | Parallel Cellular Algorithm | [06_parallel_cellular.py](06_parallel_cellular.py) |
| 7 | Gene Expression Algorithm (simplified numerical implementation) | [07_gene_expression.py](07_gene_expression.py) |

## Run

Use Python 3.8 or later.

```bash
python -m pip install -r requirements.txt
python 01_genetic_algorithm.py
```

Run each of the other scripts in the same way. All scripts use a fixed random seed for reproducibility. Program 4 saves a convergence graph as `cuckoo_convergence.png`.
