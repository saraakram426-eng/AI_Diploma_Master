def main():
    print("Main function is running")
from workshop.Preprocessing import drop_cols , get_data_info
from workshop.config import col_drop , num_col , cat_col
import pandas as pd
def main():
    # Read data
    df = pd.read_csv(data_path)

    # Drop unnecessary columns
    df = drop_cols(df, col_drop)

    # Get data information
    data_info = get_data_info(df)

    print(data_info)


if __name__ == "__main__":
    main()