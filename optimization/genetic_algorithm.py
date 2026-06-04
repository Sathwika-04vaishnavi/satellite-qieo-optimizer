import numpy as np
import time

class GeneticAlgorithm:
    def __init__(self, earth, engine, n_satellites=14,
                 population_size=30, generations=50):
        self.earth = earth
        self.engine = engine
        self.n_satellites = n_satellites
        self.population_size = population_size
        self.generations = generations
        self.best_scores = []

    def random_constellation(self):
        lats = np.random.uniform(-90, 90, self.n_satellites)
        lons = np.random.uniform(-180, 180, self.n_satellites)
        alts = np.full(self.n_satellites, 550.0)
        return np.column_stack([lats, lons, alts])

    def decode(self, chromosome):
        from models.satellite import Satellite
        return [Satellite(lat=row[0], lon=row[1], altitude_km=row[2])
                for row in chromosome]

    def fitness(self, chromosome):
        satellites = self.decode(chromosome)
        result = self.engine.compute_coverage(self.earth, satellites)
        C = result['coverage_fraction']
        O = result['overlap_fraction']
        N = self.n_satellites / 20.0
        return 0.7 * C - 0.2 * O - 0.1 * N

    def select(self, population, scores):
        scores = np.array(scores)
        scores = scores - scores.min() + 1e-6
        probs = scores / scores.sum()
        idx = np.random.choice(len(population), p=probs)
        return population[idx]

    def crossover(self, parent1, parent2):
        point = np.random.randint(1, self.n_satellites)
        child = np.vstack([parent1[:point], parent2[point:]])
        return child

    def mutate(self, chromosome, rate=0.1):
        child = chromosome.copy()
        for i in range(self.n_satellites):
            if np.random.random() < rate:
                child[i, 0] = np.random.uniform(-90, 90)
                child[i, 1] = np.random.uniform(-180, 180)
        return child

    def run(self):
        print(f"\nRunning Genetic Algorithm...")
        print(f"Population: {self.population_size} | "
              f"Generations: {self.generations} | "
              f"Satellites: {self.n_satellites}")

        start = time.time()
        population = [self.random_constellation()
                      for _ in range(self.population_size)]

        for gen in range(self.generations):
            scores = [self.fitness(c) for c in population]
            best_idx = np.argmax(scores)
            self.best_scores.append(scores[best_idx])

            if gen % 10 == 0:
                sats = self.decode(population[best_idx])
                result = self.engine.compute_coverage(self.earth, sats)
                print(f"  Gen {gen:3d} | "
                      f"Coverage: {result['coverage_percent']:.1f}% | "
                      f"Overlap: {result['overlap_fraction']*100:.1f}%")

            new_pop = [population[best_idx]]
            while len(new_pop) < self.population_size:
                p1 = self.select(population, scores)
                p2 = self.select(population, scores)
                child = self.crossover(p1, p2)
                child = self.mutate(child)
                new_pop.append(child)
            population = new_pop

        elapsed = time.time() - start
        scores = [self.fitness(c) for c in population]
        best = population[np.argmax(scores)]
        best_sats = self.decode(best)
        final = self.engine.compute_coverage(self.earth, best_sats)

        print(f"\nGA Complete in {elapsed:.1f}s")
        print(f"Final Coverage : {final['coverage_percent']:.1f}%")
        print(f"Final Overlap  : {final['overlap_fraction']*100:.1f}%")

        return best_sats, final, elapsed, self.best_scores