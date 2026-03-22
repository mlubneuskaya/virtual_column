import pandas as pd

from solution import add_virtual_column


def test_underscore_only_column_names():
    df = pd.DataFrame([[5, 10]], columns=["_", "__"])
    df_expected = pd.DataFrame([[5, 10, 50]], columns=["_", "__", "___"])
    df_result = add_virtual_column(df, "_ * __", "___")
    assert df_result.equals(df_expected), (
        f"Should handle columns named only with underscores.\nResult:\n{df_result}"
    )


def test_trailing_and_leading_underscores():
    df = pd.DataFrame([[100, 5]], columns=["price_", "_tax"])
    df_expected = pd.DataFrame([[100, 5, 95]], columns=["price_", "_tax", "final_"])
    df_result = add_virtual_column(df, "price_ - _tax", "final_")
    assert df_result.equals(df_expected), (
        f"Should handle leading and trailing underscores.\nResult:\n{df_result}"
    )
