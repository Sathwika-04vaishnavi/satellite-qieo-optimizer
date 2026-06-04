# 🛰️ Quantum-Inspired Evolutionary Optimization for Satellite Constellation Placement

![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)
![Domain](https://img.shields.io/badge/Domain-Aerospace-orange?style=flat-square)
![Project](https://img.shields.io/badge/WISER-Innovator-purple?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-green?style=flat-square)

> Benchmarking QIEO vs Genetic Algorithm for multi-objective satellite orbital placement optimization.

---

## 📡 Project Overview

This project optimizes the placement of a 14-satellite constellation 
around Earth using **Quantum-Inspired Evolutionary Optimization (QIEO)** 
and benchmarks it against a classical **Genetic Algorithm (GA)**.

### Key Results (5-Trial Average)

| Metric | GA | QIEO | Winner |
|--------|-----|------|--------|
| Coverage % | 65.6% | **67.1%** | 🏆 QIEO |
| Overlap % | 4.8% | **2.4%** | 🏆 QIEO |
| Consistency (Std) | 0.97 | **0.41** | 🏆 QIEO |
| Speed | **5.6s** | 6.9s | 🏆 GA |

**QIEO wins 3 out of 4 metrics.**

---

## 🧠 How It Works

### Earth Model
- 703 grid points at 10° latitude/longitude intervals
- Spherical geometry with great-circle distance

### Satellite Model
- 14 satellites at 550km altitude
- Coverage radius: **2557km** (computed from real orbital geometry)

### Objective Function
F = 0.7×C − 0.2×O − 0.1×N
- **C** = coverage fraction (maximize)
- **O** = overlap fraction (minimize)
- **N** = normalized satellite count (minimize)

### QIEO Mechanism
Each satellite position is encoded as quantum probability amplitudes:
|ψ⟩ = α|0⟩ + β|1⟩    where |α|² + |β|² = 1
A quantum rotation gate (δ = 0.05π) updates amplitudes toward 
better solutions — avoiding premature convergence.

---

## 📁 Project Structure
satellite_project/
│
├── models/
│   ├── earth.py          # Earth grid (703 points)
│   ├── satellite.py      # Orbital geometry model
│   └── coverage.py       # Great-circle coverage engine
│
├── optimization/
│   ├── genetic_algorithm.py   # GA baseline
│   └── qieo.py               # QIEO implementation
│
├── visualization/
│   └── globe.py          # World map + convergence chart
│
├── benchmarks/
│   └── report.py         # 5-trial benchmark runner
│
├── main.py               # Main simulation
├── RESEARCH_PAPER.md     # Full research paper
├── RESEARCH_POSTER.html  # Visual presentation poster
└── README.md             # This file

---

## 🚀 How to Run

### Install dependencies
```bash
pip install numpy matplotlib plotly scipy astropy
```

### Run main simulation
```bash
python main.py
```

### Run full benchmark (5 trials)
```bash
python benchmarks/report.py
```

### Outputs
- `coverage_map.html` — Interactive world coverage map
- `convergence_chart.html` — GA vs QIEO convergence graph

---

## 📊 Visual Results

### Coverage Map
Shows 14 satellites (red stars) placed by QIEO with cyan covered 
regions and gray uncovered regions across the globe.

### Convergence Graph
QIEO (cyan) keeps improving after generation 35 where GA (orange) 
fully stagnates — proving QIEO avoids premature convergence.

---

## 🔬 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.13 | Core development |
| NumPy | Vectorized math |
| SciPy | Optimization utilities |
| Astropy | Orbital mechanics |
| Plotly | Interactive visualization |

---

## 📄 Research Paper
Full research paper available in `RESEARCH_PAPER.md`

---

## 👩‍💻 Author
**Veera Sathwika Vaishnavi Gadamsetti**  
WISER Innovator · BQP Insider Project · 2026

---

## 📚 References
1. Han, K.H. & Kim, J.H. (2002). Quantum-inspired evolutionary algorithm for a class of combinatorial optimization.
2. SpaceX Starlink — en.wikipedia.org/wiki/Starlink
3. Wertz, J.R. (1999). Space Mission Engineering.