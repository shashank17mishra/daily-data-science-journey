import sys
from pathlib import Path
import pytest
import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "learning" / "data-analysis"))
from day_121_exploratory_data_analysis_workflow import EDAWorkflow


@pytest.fixture
def sample_df():
    """Fixture providing a sample DataFrame with numeric, string, and missing values."""
    return pd.DataFrame({
        "age": [25, 30, 35, 40, 120, np.nan],
        "salary": [50000, 60000, 55000, 65000, 70000, 80000],
        "department": ["HR", "IT", "IT", "Finance", "HR", np.nan]
    })


def test_eda_initialization(sample_df):
    eda = EDAWorkflow(sample_df)
    assert len(eda.df) == 6
    with pytest.raises(TypeError):
        EDAWorkflow([1, 2, 3])


def test_missing_data_report(sample_df):
    eda = EDAWorkflow(sample_df)
    report = eda.get_missing_data_report()
    assert isinstance(report, pd.DataFrame)
    assert "missing_count" in report.columns
    assert "missing_percentage" in report.columns
    assert report.loc["age", "missing_count"] == 1
    assert report.loc["department", "missing_count"] == 1
    assert report.loc["salary", "missing_count"] == 0


def test_summary_statistics(sample_df):
    eda = EDAWorkflow(sample_df)
    stats = eda.get_summary_statistics()
    assert "numeric" in stats
    assert "categorical" in stats
    assert "age" in stats["numeric"]
    assert "salary" in stats["numeric"]
    assert "department" in stats["categorical"]
    assert stats["categorical"]["department"]["unique"] == 3
    assert stats["categorical"]["department"]["top"] in ["HR", "IT"]


def test_detect_outliers_iqr(sample_df):
    eda = EDAWorkflow(sample_df)
    result = eda.detect_outliers("age", method="iqr", threshold=1.5)
    assert result["column"] == "age"
    assert result["method"] == "iqr"
    assert result["outlier_count"] == 1
    assert 4 in result["outlier_indices"]


def test_detect_outliers_zscore(sample_df):
    eda = EDAWorkflow(sample_df)
    result = eda.detect_outliers("age", method="zscore", threshold=1.5)
    assert result["column"] == "age"
    assert result["method"] == "zscore"
    assert result["outlier_count"] >= 1
    assert 4 in result["outlier_indices"]


def test_detect_outliers_error_cases(sample_df):
    eda = EDAWorkflow(sample_df)
    with pytest.raises(KeyError):
        eda.detect_outliers("non_existent_col")
    with pytest.raises(ValueError):
        eda.detect_outliers("department")
    with pytest.raises(ValueError):
        eda.detect_outliers("age", method="invalid_method")


def test_calculate_correlations(sample_df):
    eda = EDAWorkflow(sample_df)
    corr = eda.calculate_correlations(method="pearson")
    assert isinstance(corr, pd.DataFrame)
    assert corr.shape == (2, 2)
    assert "age" in corr.columns
    assert "salary" in corr.columns
    with pytest.raises(ValueError):
        eda.calculate_correlations(method="invalid_corr")

    cat_df = pd.DataFrame({"dept": ["HR", "IT"]})
    eda_cat = EDAWorkflow(cat_df)
    with pytest.raises(ValueError):
        eda_cat.calculate_correlations()


def test_generate_visualization_specs(sample_df):
    eda = EDAWorkflow(sample_df)
    specs = eda.generate_visualization_specs()
    assert isinstance(specs, list)
    chart_types = [s["chart_type"] for s in specs]
    assert "histogram" in chart_types
    assert "bar" in chart_types
    assert "heatmap" in chart_types
