import numpy as np
import time

class QIEO:
    def __init__(self, earth, engine, n_satellites=14,
                 population_size=30, generations=50):
        self.earth = earth
        self.engine = engine
        self.n_satellites = n_satellites
        self.population_size = population_size
        self.generations = generations
        self.best_scores = []
        # Each satellite has 2 variables (lat, lon)
        # Each variable encoded with n_bits
        self.n_bits = 10
        self.n_vars = n_satellites * 2

    def init_quantum_population(self):
        # Each qubit initialized to equal superposition
        # alpha^2 + beta^2 = 1, start at 45 degrees
        angles = np.full((self.population_size, self.n_vars, self.n_bits),
                         np.pi / 4)
        return angles

    def measure(self, angles):
        # Collapse quantum state to classical bit string
        probs = np.sin(angles) ** 2
        bits = (np.random.random(angles.shape) < probs).astype(int)
        return bits

    def decode_bits(self, bits):
        # Convert bit strings to satellite positions
        from models.satellite import Satellite
        satellites = []
        for i in range(self.n_satellites):
            lat_bits = bits[i * 2]
            lon_bits = bits[i * 2 + 1]

            # Convert binary to decimal in [0, 1]
            lat_val = sum(b * (2 ** (self.n_bits - j - 1))
                         for j, b in enumerate(lat_bits))
            lon_val = sum(b * (2 ** (self.n_bits - j - 1))
                         for j, b in enumerate(lon_bits))

            max_val = 2 ** self.n_bits - 1
            lat = (lat_val / max_val) * 180 - 90    # [-90, 90]
            lon = (lon_val / max_val) * 360 - 180   # [-180, 180]

            satellites.append(Satellite(lat=lat, lon=lon,
                                        altitude_km=550))
        return satellites

    def fitness(self, bits):
        satellites = self.decode_bits(bits)
        result = self.engine.compute_coverage(self.earth, satellites)
        C = result['coverage_fraction']
        O = result['overlap_fraction']
        N = self.n_satellites / 20.0
        return 0.7 * C - 0.2 * O - 0.1 * N

    def update_angles(self, angles, bits, best_bits, delta=0.05 * np.pi):
        # Quantum rotation gate — rotate toward best solution
        new_angles = angles.copy()
        for i in range(self.population_size):
            for v in range(self.n_vars):
                for b in range(self.n_bits):
                    if bits[i, v, b] != best_bits[v, b]:
                        # Rotate angle toward best
                        if best_bits[v, b] == 1:
                            new_angles[i, v, b] += delta
                        else:
                            new_angles[i, v, b] -= delta
                        # Clamp to valid range
                        new_angles[i, v, b] = np.clip(
                            new_angles[i, v, b], 0.01, np.pi / 2 - 0.01
                        )
        return new_angles

    def run(self):
        print(f"\nRunning QIEO...")
        print(f"Population: {self.population_size} | "
              f"Generations: {self.generations} | "
              f"Satellites: {self.n_satellites}")

        start = time.time()
        angles = self.init_quantum_population()
        best_bits = None
        best_fitness = -np.inf

        for gen in range(self.generations):
            # Measure: collapse quantum states
            all_bits = self.measure(angles)

            # Evaluate fitness of each collapsed solution
            scores = []
            for i in range(self.population_size):
                score = self.fitness(all_bits[i])
                scores.append(score)

                if score > best_fitness:
                    best_fitness = score
                    best_bits = all_bits[i].copy()

            self.best_scores.append(best_fitness)

            # Update quantum angles toward best solution
            angles = self.update_angles(angles, all_bits, best_bits)

            if gen % 10 == 0:
                sats = self.decode_bits(best_bits)
                result = self.engine.compute_coverage(self.earth, sats)
                print(f"  Gen {gen:3d} | "
                      f"Coverage: {result['coverage_percent']:.1f}% | "
                      f"Overlap: {result['overlap_fraction']*100:.1f}%")

        elapsed = time.time() - start
        best_sats = self.decode_bits(best_bits)
        final = self.engine.compute_coverage(self.earth, best_sats)

        print(f"\nQIEO Complete in {elapsed:.1f}s")
        print(f"Final Coverage : {final['coverage_percent']:.1f}%")
        print(f"Final Overlap  : {final['overlap_fraction']*100:.1f}%")

        return best_sats, final, elapsed, self.best_scores