import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.earth import Earth
from models.coverage import CoverageEngine
from optimization.genetic_algorithm import GeneticAlgorithm
from optimization.qieo import QIEO

def run_multiple_trials(n_trials=5):
    earth = Earth(step=10)
    engine = CoverageEngine()

    ga_coverages, ga_overlaps, ga_times = [], [], []
    qieo_coverages, qieo_overlaps, qieo_times = [], [], []

    print("="*60)
    print("RUNNING FULL BENCHMARK — 5 TRIALS EACH")
    print("="*60)

    for trial in range(n_trials):
        print(f"\nTrial {trial + 1}/{n_trials}")

        ga = GeneticAlgorithm(earth, engine, n_satellites=14,
                              population_size=30, generations=50)
        _, ga_result, ga_time, _ = ga.run()
        ga_coverages.append(ga_result['coverage_percent'])
        ga_overlaps.append(ga_result['overlap_fraction'] * 100)
        ga_times.append(ga_time)

        qieo = QIEO(earth, engine, n_satellites=14,
                    population_size=30, generations=50)
        _, qieo_result, qieo_time, _ = qieo.run()
        qieo_coverages.append(qieo_result['coverage_percent'])
        qieo_overlaps.append(qieo_result['overlap_fraction'] * 100)
        qieo_times.append(qieo_time)

    import numpy as np
    print("\n" + "="*60)
    print("FINAL BENCHMARK REPORT — AVERAGED OVER 5 TRIALS")
    print("="*60)
    print(f"{'Metric':<25} {'GA Mean':>10} {'GA Std':>8} "
          f"{'QIEO Mean':>10} {'QIEO Std':>8}")
    print("-"*60)
    print(f"{'Coverage %':<25} "
          f"{float(np.mean(ga_coverages)):>9.1f}% "
          f"{float(np.std(ga_coverages)):>7.2f} "
          f"{float(np.mean(qieo_coverages)):>9.1f}% "
          f"{float(np.std(qieo_coverages)):>7.2f}")
    print(f"{'Overlap %':<25} "
          f"{float(np.mean(ga_overlaps)):>9.1f}% "
          f"{float(np.std(ga_overlaps)):>7.2f} "
          f"{float(np.mean(qieo_overlaps)):>9.1f}% "
          f"{float(np.std(qieo_overlaps)):>7.2f}")
    print(f"{'Time (s)':<25} "
          f"{float(np.mean(ga_times)):>9.1f}s "
          f"{float(np.std(ga_times)):>7.2f} "
          f"{float(np.mean(qieo_times)):>9.1f}s "
          f"{float(np.std(qieo_times)):>7.2f}")
    print("="*60)

    print("\nKEY FINDINGS:")
    cov_diff = float(np.mean(qieo_coverages)) - float(np.mean(ga_coverages))
    ovl_diff = float(np.mean(ga_overlaps)) - float(np.mean(qieo_overlaps))
    time_diff = float(np.mean(qieo_times)) - float(np.mean(ga_times))

    print(f"  QIEO improves coverage by    : +{cov_diff:.1f}%")
    print(f"  QIEO reduces overlap by      : +{ovl_diff:.1f}%")
    if time_diff > 0:
        print(f"  GA is faster by              :  {abs(time_diff):.1f}s")
    else:
        print(f"  QIEO is faster by            :  {abs(time_diff):.1f}s")

if __name__ == "__main__":
    run_multiple_trials(n_trials=5)