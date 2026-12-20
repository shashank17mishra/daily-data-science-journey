import pandas as pd


def sanitize_names(series: pd.Series) -> pd.Series:
    """Sanitize name strings by stripping whitespace and converting to title case.

    Replaces multiple spaces between words with a single space.
    """
    return (
        series.astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )


def extract_email_info(series: pd.Series) -> pd.DataFrame:
    """Extract username and domain from email addresses using regex named groups.

    Returns a DataFrame with columns ['username', 'domain'].
    Invalid emails yield NaN values for both columns.
    """
    pattern = r"^(?P<username>[a-zA-Z0-9._%+-]+)@(?P<domain>[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})$"
    return series.astype(str).str.extract(pattern)


def filter_by_keyword(
    df: pd.DataFrame, column: str, keyword: str, case: bool = False
) -> pd.DataFrame:
    """Filter DataFrame rows where string column contains the target keyword.

    Parameters
    ----------
    df : pd.DataFrame
        Input DataFrame.
    column : str
        Column name to search within.
    keyword : str
        Substring to search for.
    case : bool, default False
        Whether the search is case-sensitive.

    Returns
    -------
    pd.DataFrame
        Filtered copy of the original DataFrame.
    """
    mask = (
        df[column]
        .astype(str)
        .str.contains(keyword, case=case, na=False, regex=False)
    )
    return df[mask].copy()


def parse_and_explode_tags(
    df: pd.DataFrame, column: str, delimiter: str = ","
) -> pd.Series:
    """Split delimited string tags, explode into rows, strip whitespace, and convert to lower case."""
    return (
        df[column]
        .astype(str)
        .str.split(delimiter)
        .explode()
        .str.strip()
        .str.lower()
    )


def standardize_phone_numbers(series: pd.Series) -> pd.Series:
    """Standardize 10-digit phone numbers into (XXX) XXX-XXXX format.

    Strips non-digit characters and leading US country code ('1').
    Non-matching inputs produce NaN values.
    """
    digits = series.astype(str).str.replace(r"\D", "", regex=True)
    digits = digits.str.replace(r"^1(\d{10})$", r"\1", regex=True)

    valid = digits.str.len() == 10
    formatted = (
        "("
        + digits.str.slice(0, 3)
        + ") "
        + digits.str.slice(3, 6)
        + "-"
        + digits.str.slice(6, 10)
    )
    return formatted.where(valid, None)
