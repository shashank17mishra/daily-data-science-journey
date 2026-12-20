import pandas as pd
import pytest
from learning.pandas.day_109_pandas_string_operations import (
    extract_email_info,
    filter_by_keyword,
    parse_and_explode_tags,
    sanitize_names,
    standardize_phone_numbers,
)


def test_sanitize_names():
    raw_names = pd.Series(["  john   DOE ", "ALICE  smith ", "  bob"])
    result = sanitize_names(raw_names)
    expected = pd.Series(["John Doe", "Alice Smith", "Bob"])
    pd.testing.assert_series_equal(result, expected)


def test_extract_email_info():
    emails = pd.Series(["user.name@example.com", "invalid-email", "admin@domain.org"])
    result = extract_email_info(emails)

    assert "username" in result.columns
    assert "domain" in result.columns
    assert result.loc[0, "username"] == "user.name"
    assert result.loc[0, "domain"] == "example.com"
    assert pd.isna(result.loc[1, "username"])
    assert result.loc[2, "username"] == "admin"
    assert result.loc[2, "domain"] == "domain.org"


def test_filter_by_keyword():
    df = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "description": ["Python Data Science", "Java Spring Boot", "python automation", "C++ Deep Learning"]
    })

    # Case-insensitive search
    res_ci = filter_by_keyword(df, "description", "python", case=False)
    assert len(res_ci) == 2
    assert list(res_ci["id"]) == [1, 3]

    # Case-sensitive search
    res_cs = filter_by_keyword(df, "description", "python", case=True)
    assert len(res_cs) == 1
    assert list(res_cs["id"]) == [3]


def test_parse_and_explode_tags():
    df = pd.DataFrame({
        "item": ["A", "B"],
        "tags": [" Python, ML , AI ", "DevOps, Cloud "]
    })
    result = parse_and_explode_tags(df, "tags")
    assert list(result) == ["python", "ml", "ai", "devops", "cloud"]


def test_standardize_phone_numbers():
    phones = pd.Series(["123-456-7890", "+1 (123) 456-7890", "12345", "987.654.3210"])
    result = standardize_phone_numbers(phones)

    assert result.iloc[0] == "(123) 456-7890"
    assert result.iloc[1] == "(123) 456-7890"
    assert pd.isna(result.iloc[2])
    assert result.iloc[3] == "(987) 654-3210"
