# Day 090: A/B Testing & Sample Size Calculation

## Overview
Comprehensive implementation of statistical tools for A/B testing, including sample size estimation for proportion and continuous metrics, two-sample Z-testing for proportions, and Wald's Sequential Probability Ratio Test (SPRT).

## Objectives
- Understand practical application of A/B Testing & Sample Size Calculation.
- Write executable verification tests.

## Key Concepts
A/B testing is a foundational methodology for experimental design and data-driven decision making. This module provides essential tools for both planning and evaluating experiments:

1. **Sample Size Calculation**: Computes the required sample size per variant for discrete binary metrics (proportions) and continuous metrics (means). Calculating sample size upfront prevents underpowered experiments (false negatives) and unnecessary exposure/over-testing.
2. **Proportion Z-Test Analysis**: Evaluates conversion rate differences using standard normal approximation. Calculates absolute and relative differences, standard errors, Z-statistic, p-value, and confidence intervals.
3. **Sequential Testing (SPRT)**: Implements Wald's Sequential Probability Ratio Test for continuous monitoring of binary event streams, allowing early stopping for strong effects while controlling Type I and Type II error rates.
