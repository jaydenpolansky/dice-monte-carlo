# Dice Roll Monte Carlo Simulation

A Python simulation that uses the Monte Carlo method to estimate probability distributions of dice sums and compares empirical results to theoretical probabilities.

## Overview

This project simulates rolling multiple dice thousands of times to empirically estimate:
- The probability distribution of possible sums
- Mean and variance of the outcomes
- 95% confidence intervals for the true mean

The empirical results are then compared against exact theoretical probabilities computed using combinatorics.

## Features

- **Monte Carlo Simulation**: Roll any number of dice across hundreds of thousands of trials
- **Custom Max-Heap**: Built from scratch to efficiently find the most frequent outcomes
- **Statistical Analysis**: Computes mean, variance, and confidence intervals
- **Theoretical Comparison**: Validates simulation accuracy against known probabilities
- **Batch Processing**: Uses a deque to manage multiple independent simulation runs

## Data Structures & Concepts Demonstrated

| Component | Purpose |
|-----------|---------|
| `MaxHeap` class | Custom heap implementation for finding top-k frequent outcomes |
| `deque` | Queue-based batch job processing |
| `itertools.product` | Enumerate all possible dice combinations for theoretical calculation |
| Dictionary | Frequency counting and probability mapping |

## Usage

```bash
python dice_simulation.py
```

You can modify the simulation parameters in `main()`:

```python
num_dice = 5       # Number of dice to roll
num_trials = 100000  # Rolls per simulation
num_batches = 5    # Independent simulations for confidence interval
```

## Example Output

```
============================================================
DICE ROLL MONTE CARLO SIMULATION
============================================================

Simulating 100,000 rolls with 5 dice...

                     SUMMARY STATISTICS                     
------------------------------------------------------------
  Empirical Mean:     17.4789
  Empirical Variance: 14.6603
  Theoretical Mean:   17.5000

                  TOP 5 MOST FREQUENT SUMS                  
------------------------------------------------------------
  Sum 18: 9,978 times (9.98%)
  Sum 17: 9,845 times (9.84%)
  Sum 19: 9,547 times (9.55%)
  Sum 16: 9,386 times (9.39%)
  Sum 20: 8,405 times (8.40%)

           EMPIRICAL VS THEORETICAL PROBABILITIES           
------------------------------------------------------------
  Sum      Empirical    Theoretical  Difference  
  5        0.0002       0.0001       0.0001      
  6        0.0005       0.0006       0.0001      
  7        0.0020       0.0019       0.0001      
  8        0.0045       0.0045       0.0000      
  9        0.0100       0.0090       0.0010      
  10       0.0166       0.0162       0.0004      
  ...
  25       0.0159       0.0162       0.0003      
  26       0.0089       0.0090       0.0001      
  27       0.0043       0.0045       0.0002      
  28       0.0021       0.0019       0.0002      
  29       0.0006       0.0006       0.0001      
  30       0.0001       0.0001       0.0000      

           CONFIDENCE INTERVAL (from 5 batches)           
------------------------------------------------------------
  Batch means: ['17.4919', '17.4876', '17.5041', '17.4847', '17.4962']
  95% CI for mean sum: (17.4862, 17.4996)
```

## How It Works

1. **Simulation**: Roll `num_dice` dice `num_trials` times, recording each sum
2. **Histogram**: Count how often each sum occurs
3. **Probabilities**: Convert counts to empirical probabilities
4. **Theoretical**: Enumerate all possible dice combinations (6^n) to get exact probabilities
5. **Top Outcomes**: Use a max-heap to efficiently extract the most frequent sums
6. **Confidence Interval**: Run multiple batches and compute 95% CI using z-score

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Author

Jayden Polansky
