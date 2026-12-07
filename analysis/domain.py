"""Validate the iris-kmeans source before analysis."""


def validate(df):
    required = set([])
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing fields: {sorted(missing)}")
    if df.empty:
        raise ValueError("Input has no records")
    if df.columns.has_duplicates:
        raise ValueError("Duplicate input columns")
    return df
