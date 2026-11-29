import pytest
import math
from learning.statistics.day_090_ab_testing_sample_size import (
    sample_size_proportions,
    sample_size_means,
    analyze_proportion_ab_test,
    sequential_sprt_bernoulli,
)


def test_sample_size_proportions_valid():
    # Baseline 10%, MDE +2% (absolute 0.02), alpha 0.05, power 0.80
    n = sample_size_proportions(p1=0.10, mde=0.02, alpha=0.05, power=0.80)
    assert isinstance(n, int)
    assert 3600 <= n <= 4000


def test_sample_size_proportions_invalid_inputs():
    with pytest.raises(ValueError):
        sample_size_proportions(p1=1.5, mde=0.02)
    with pytest.raises(ValueError):
        sample_size_proportions(p1=0.95, mde=0.10)
    with pytest.raises(ValueError):
        sample_size_proportions(p1=0.10, mde=0.02, alpha=0.0)


def test_sample_size_means_valid():
    # std_dev 10.0, mde 2.0, alpha 0.05, power 0.80
    n = sample_size_means(std_dev=10.0, mde=2.0, alpha=0.05, power=0.80)
    assert isinstance(n, int)
    # n = 2 * ((1.96 + 0.8416) * 10 / 2)^2 ~= 393
    assert 390 <= n <= 400


def test_sample_size_means_invalid_inputs():
    with pytest.raises(ValueError):
        sample_size_means(std_dev=-1.0, mde=2.0)
    with pytest.raises(ValueError):
        sample_size_means(std_dev=10.0, mde=0.0)


def test_analyze_proportion_ab_test_significant():
    # 10% control vs 14% treatment with 2000 samples each -> should be significant
    res = analyze_proportion_ab_test(
        success_control=200, total_control=2000,
        success_treatment=280, total_treatment=2000,
        alpha=0.05
    )
    assert res["p1"] == 0.10
    assert res["p2"] == 0.14
    assert pytest.approx(res["absolute_difference"], abs=1e-5) == 0.04
    assert pytest.approx(res["relative_difference"], abs=1e-5) == 0.40
    assert res["p_value"] < 0.05
    assert res["is_significant"] is True
    assert res["ci_lower"] < res["absolute_difference"] < res["ci_upper"]


def test_analyze_proportion_ab_test_non_significant():
    # 10% control vs 10.2% treatment with 100 samples each -> not significant
    res = analyze_proportion_ab_test(
        success_control=10, total_control=100,
        success_treatment=11, total_treatment=100,
        alpha=0.05
    )
    assert res["is_significant"] is False
    assert res["p_value"] > 0.05


def test_analyze_proportion_ab_test_invalid_inputs():
    with pytest.raises(ValueError):
        analyze_proportion_ab_test(-1, 100, 10, 100)
    with pytest.raises(ValueError):
        analyze_proportion_ab_test(50, 40, 10, 100)


def test_sequential_sprt_reject_h0():
    # Sequence with high conversion rate (p1 = 0.3 vs p0 = 0.1)
    stream = [1] * 30
    res = sequential_sprt_bernoulli(stream, p0=0.1, p1=0.3, alpha=0.05, beta=0.20)
    assert res["decision"] == "reject_h0"
    assert res["stopped_at"] is not None
    assert res["stopped_at"] < 30


def test_sequential_sprt_accept_h0():
    # Sequence with low conversion rate matching p0
    stream = [0] * 30
    res = sequential_sprt_bernoulli(stream, p0=0.1, p1=0.3, alpha=0.05, beta=0.20)
    assert res["decision"] == "accept_h0"
    assert res["stopped_at"] is not None


def test_sequential_sprt_continue():
    # Short stream that doesn't breach bound
    stream = [1, 0, 1, 0]
    res = sequential_sprt_bernoulli(stream, p0=0.1, p1=0.3, alpha=0.05, beta=0.20)
    assert res["decision"] == "continue"
    assert res["stopped_at"] is None


def test_sequential_sprt_invalid():
    with pytest.raises(ValueError):
        sequential_sprt_bernoulli([1, 2, 0], p0=0.1, p1=0.2)
    with pytest.raises(ValueError):
        sequential_sprt_bernoulli([1, 0], p0=0.2, p1=0.2)
