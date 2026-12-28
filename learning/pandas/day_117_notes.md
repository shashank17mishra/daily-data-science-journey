# Day 117: Pandas Exponentially Weighted Metrics

## Overview
Comprehensive implementation of Pandas Exponentially Weighted Metrics (EWM), including EWM mean calculation with flexible decay parameters (span, center of mass, half-life, alpha), EWM standard deviation and variance, moving EWM correlation, and dynamic volatility bands.

## Objectives
- Master data manipulation using Pandas Exponentially Weighted Metrics.
- Verify data transformation outputs.

## Key Concepts
### Pandas Exponentially Weighted Metrics (EWM)

Exponentially Weighted Moving (EWM) metrics apply exponentially decreasing weights over time to emphasize recent observations over historical ones.

#### Key Formulae and Decay Parameters
1. **Smoothing Factor ($\alpha$):** Defines the weight decay step-by-step ($0 < \alpha \le 1$).
   - **Span ($s$):** $\alpha = \frac{2}{s + 1}$ for $s \ge 1$.
   - **Center of Mass ($c$):** $\alpha = \frac{1}{1 + c}$ for $c \ge 0$.
   - **Half-Life ($h$):** $\alpha = 1 - \exp\left(\frac{-\ln 2}{h}\right)$ for $h > 0$.

2. **EWM Mean:**
   $$\hat{y}_t = \frac{\sum_{i=0}^t w_i x_{t-i}}{\sum_{i=0}^t w_i}$$
   where $w_i = (1 - \alpha)^i$.

3. **Floating Point Tolerance in Numerical Testing:**
   When testing bounding properties (such as correlation being in $[-1, 1]$), strict inequalities (`corr <= 1.0`) can fail due to IEEE 754 float precision (e.g. `1.0000000000000002`). Using tolerance bounds like `-1.0 - 1e-6 <= corr <= 1.0 + 1e-6` or `np.testing.assert_allclose` avoids false test failures.
