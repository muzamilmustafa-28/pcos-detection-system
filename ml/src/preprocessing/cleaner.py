import pandas as pd
def clean_column_names(df:pd.DataFrame)-> pd.DataFrame:
    """
    Remove leading and trailing spaces from column names.
    """
    df = df.copy()
    df.columns = df.columns.str.strip()
    return df