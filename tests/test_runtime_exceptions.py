import pandas as pd

from solution import add_virtual_column


def test_missing_column_in_dataframe():
    df = pd.DataFrame([[1]], columns=["a"])
    df_result = add_virtual_column(df, "a + b", "c")
    assert isinstance(df_result, pd.DataFrame) and df_result.empty, (
        "Should return empty DF when a column in the role is missing."
    )


def test_incompatible_data_types():
    df = pd.DataFrame([[10, "five"]], columns=["val_a", "val_b"])
    df_result = add_virtual_column(df, "val_a - val_b", "result")
    assert df_result.empty, (
        "Should return empty DF when performing subtraction on incompatible types (int and str)."
    )


def test_unsupported_math_on_strings():
    df = pd.DataFrame([["hello", "world"]], columns=["a", "b"])
    df_result = add_virtual_column(df, "a * b", "c")
    assert df_result.empty, (
        "Should return empty DF when attempting to multiply two strings."
    )
