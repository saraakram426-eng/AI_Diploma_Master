import pandas as pd
from config import col_drop
def drop_cols(df : pd.DataFrame ,cols : list[str])-> pd.DataFrame:
    """
    Drop specific cols from DataFrame

    Arges:

    Returns:
    
    """
    
    return df.drop(columns=cols)

def get_data_info(df):
    return pd.DataFrame({"dtype": df.dtypes , "nunique": df.nunique()}).T