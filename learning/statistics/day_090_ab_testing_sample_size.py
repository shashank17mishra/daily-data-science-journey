import math
from typing import Dict, Any, List
from scipy import stats


def sample_size_proportions(
    p1: float, mde: float, alpha: float = 0.05, power: float = 0.8
) -> int:
    """Calculate required sample size per group for a two-sample proportion Z-test.

    Parameters:
        p1: Baseline conversion rate (0 < p1 < 1)
        mde: Minimum Detectable Effect (absolute difference p2 - p1)
        alpha: Significance level / Type I error rate (default 0.05)
        power: Statistical power 1 - beta (default 0.8)

    Returns:
        Required sample size per variant (rounded up to nearest integer)
    """
    if not (0 < p1 < 1):
        raise ValueError("Baseline proportion p1 must be between 0 and 1.")
    p2 = p1 + mde
    if not (0 < p2 < 1):
        raise ValueError("Target proportion (p1 + mde) must be between 0 and 1.")
    if not (0 < alpha < 1) or not (0 < power < 1):
        raise ValueError("alpha and power must be strictly between 0 and 1.")

    z_alpha = stats.norm.ppf(1 - alpha / 2)
    z_beta = stats.norm.ppf(power)

    p_bar = (p1 + p2) / 2
    numerator = (
        z_alpha * math.sqrt(2 * p_bar * (1 - p_bar))
        + z_beta * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    ) ** 2
    denominator = (p2 - p1) ** 2

    return math.ceil(numerator / denominator)


def sample_size_means(
    std_dev: float, mde: float, alpha: float = 0.05, power: float = 0.8
) -> int:
    """Calculate required sample size per group for comparing continuous means.

    Parameters:
        std_dev: Pooled standard deviation of the metric
        mde: Minimum Detectable Effect (absolute difference in means)
        alpha: Significance level (default 0.05)
        power: Statistical power (default 0.8)

    Returns:
        Required sample size per group (rounded up to nearest integer)
    """
    if std_dev <= 0:
        raise ValueError("Standard deviation must be strictly positive.")
    if mde == 0:
        raise ValueError("Minimum detectable effect cannot be zero.")
    if not (0 < alpha < 1) or not (0 < power < 1):
        raise ValueError("alpha and power must be strictly between 0 and 1.")

    z_alpha = stats.norm.ppf(1 - alpha / 2)
    z_beta = stats.norm.ppf(power)

    n = 2 * ((z_alpha + z_beta) * std_dev / mde) ** 2
    return math.ceil(n)


def analyze_proportion_ab_test(
    success_control: int,
    total_control: int,
    success_treatment: int,
    total_treatment: int,
    alpha: float = 0.05,
) -> Dict[str, Any]:
    """Perform a two-sample Z-test to evaluate difference between two proportions.

    Parameters:
        success_control: Successes in control group
        total_control: Total sample size in control group
        success_treatment: Successes in treatment group
        total_treatment: Total sample size in treatment group
        alpha: Significance level

    Returns:
        Dictionary containing test metrics, p-value, confidence interval, and decision.
    """
    if total_control <= 0 or total_treatment <= 0:
        raise ValueError("Total sample sizes must be strictly positive.")
    if not (0 <= success_control <= total_control) or not (
        0 <= success_treatment <= total_treatment
    ):
        raise ValueError("Success counts must be between 0 and total sample size.")
    if not (0 < alpha < 1):
        raise ValueError("alpha must be between 0 and 1.")

    p1 = success_control / total_control
    p2 = success_treatment / total_treatment
    abs_diff = p2 - p1
    rel_diff = abs_diff / p1 if p1 > 0 else float("inf")

    # Pooled standard error under null hypothesis H0: p1 == p2
    p_pooled = (success_control + success_treatment) / (
        total_control + total_treatment
    )
    se_pooled = math.sqrt(
        p_pooled * (1 - p_pooled) * (1 / total_control + 1 / total_treatment)
    )

    z_stat = abs_diff / se_pooled if se_pooled > 0 else 0.0
    p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))

    # Unpooled standard error for confidence interval
    se_unpooled = math.sqrt(
        (p1 * (1 - p1) / total_control) + (p2 * (1 - p2) / total_treatment)
    )
    z_critical = stats.norm.ppf(1 - alpha / 2)
    ci_lower = abs_diff - z_critical * se_unpooled
    ci_upper = abs_diff + z_critical * se_unpooled

    return {
        "p1": p1,
        "p2": p2,
        "absolute_difference": abs_diff,
        "relative_difference": rel_diff,
        "z_stat": z_stat,
        "p_value": p_value,
        "ci_lower": ci_lower,
        "ci_upper": ci_upper,
        "is_significant": bool(p_value < alpha),
    }


def sequential_sprt_bernoulli(
    observations: List[int],
    p0: float,
    p1: float,
    alpha: float = 0.05,
    beta: float = 0.20,
) -> Dict[str, Any]:
    """Perform Wald's Sequential Probability Ratio Test (SPRT) on binary stream.

    Parameters:
        observations: List of binary outcomes (0 or 1)
        p0: Null hypothesis conversion probability
        p1: Alternative hypothesis conversion probability
        alpha: Desired Type I error bound
        beta: Desired Type II error bound

    Returns:
        Dict with decision ('reject_h0', 'accept_h0', 'continue'), test statistic, and stopping step.
    """
    if not (0 < p0 < 1) or not (0 < p1 < 1):
        raise ValueError("Proportions p0 and p1 must be between 0 and 1.")
    if p0 == p1:
        raise ValueError("p0 and p1 must be distinct.")
    if not (0 < alpha < 1) or not (0 < beta < 1):
        raise ValueError("alpha and beta must be strictly between 0 and 1.")

    lower_bound = math.log(beta / (1 - alpha))
    upper_bound = math.log((1 - beta) / alpha)

    log_ratio_success = math.log(p1 / p0)
    log_ratio_failure = math.log((1 - p1) / (1 - p0))

    llr = 0.0
    decision = "continue"
    stopped_at = None

    for idx, obs in enumerate(observations, start=1):
        if obs not in (0, 1):
            raise ValueError("All observations must be binary (0 or 1).")

        llr += log_ratio_success if obs == 1 else log_ratio_failure

        if llr >= upper_bound:
            decision = "reject_h0"
            stopped_at = idx
            break
        elif llr <= lower_bound:
            decision = "accept_h0"
            stopped_at = idx
            break

    return {
        "decision": decision,
        "log_likelihood_ratio": llr,
        "stopped_at": stopped_at,
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
    }
