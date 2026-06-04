import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.earth import Earth
from models.coverage import CoverageEngine
from visualization.globe import GlobeVisualizer
from optimization.genetic_algorithm import GeneticAlgorithm
from optimization.qieo import QIEO

earth = Earth(step=10)
engine = CoverageEngine()
viz = GlobeVisualizer()

# Run GA
ga = GeneticAlgorithm(earth, engine, n_satellites=14,
                      population_size=30, generations=50)
ga_sats, ga_result, ga_time, ga_scores = ga.run()

# Run QIEO
qieo = QIEO(earth, engine, n_satellites=14,
            population_size=30, generations=50)
qieo_sats, qieo_result, qieo_time, qieo_scores = qieo.run()

# Print comparison
print("\n" + "="*50)
print("BENCHMARK COMPARISON")
print("="*50)
print(f"{'Metric':<20} {'GA':>10} {'QIEO':>10}")
print(f"{'Coverage %':<20} "
      f"{ga_result['coverage_percent']:>9.1f}% "
      f"{qieo_result['coverage_percent']:>9.1f}%")
print(f"{'Overlap %':<20} "
      f"{ga_result['overlap_fraction']*100:>9.1f}% "
      f"{qieo_result['overlap_fraction']*100:>9.1f}%")
print(f"{'Time (s)':<20} {ga_time:>9.1f}s {qieo_time:>9.1f}s")
print("="*50)

# Show QIEO map
viz.plot(earth, qieo_sats, engine)
viz.plot_convergence(ga_scores, qieo_scores)