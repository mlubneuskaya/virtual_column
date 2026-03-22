import re

import pandas


def add_virtual_column(
    df: pandas.DataFrame, role: str, new_column: str
) -> pandas.DataFrame:
    def is_legal(name: str) -> bool:
        name = name.strip()
        return bool(name) and all(c.isalpha() or c == "_" for c in name)

    columns = re.split(r"\+|-|\*", role)

    if len(columns) != 2:
        return pandas.DataFrame([])

    if not all(is_legal(col.strip()) for col in [*columns, new_column]):
        return pandas.DataFrame([])

    try:
        new_df = df.copy(deep=True)
        new_df[new_column] = df.eval(role)
        return new_df
    except (pandas.errors.UndefinedVariableError, TypeError, ValueError, KeyError):
        return pandas.DataFrame([])
