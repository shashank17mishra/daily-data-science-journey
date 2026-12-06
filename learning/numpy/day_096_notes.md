# Day 096: NumPy Random Sampling & Seeds

## Overview
Learn to manage pseudorandom number generation in NumPy using the modern Generator API (`default_rng`). Implement reproducible synthetic dataset creation, random train-test splitting, and statistical bootstrap resampling.

## Objectives
- Master data manipulation using NumPy Random Sampling & Seeds.
- Verify data transformation outputs.

## Key Concepts
### Key Concepts in NumPy Random Sampling

1. **Modern Generator API (`np.random.default_rng`)**:
   - NumPy 1.17 introduced `default_rng(seed)` as the recommended way to initialize pseudorandom number generators.
   - Unlike legacy functions like `np.random.seed()` (which set global state across the process), `default_rng` creates an independent instance using the `PCG64` bit generator, making code thread-safe and isolated.

2. **Sampling Distributions**:
   - `rng.normal(loc, scale, size)` generates normally distributed float numbers.
   - `rng.choice(a, size, replace)` picks elements randomly from a pool array.
   - `rng.binomial(n, p, size)` models Bernoulli trials (when n=1) or binomially distributed events.
   - `rng.permutation(n)` returns a randomly shuffled range of indices standard for dataset splitting.
   - `rng.integers(low, high, size)` draws uniformly distributed integers, useful for indexed bootstrap resampling.
