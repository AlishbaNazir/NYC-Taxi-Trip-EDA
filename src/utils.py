import pandas as pd
import os

def load_dataset(file_path):
    """
    Load a parquet dataset.

    Parameters:
        file_path (str): Path to parquet file.

    Returns:
        pandas.DataFrame
    """
    return pd.read_parquet(file_path)


def log_step(step_name, before_rows, after_rows):
    """
    Print cleaning summary.
    """

    removed = before_rows - after_rows

    print("\n" + "=" * 50)
    print(step_name)
    print("=" * 50)

    print(f"Rows Before : {before_rows:,}")
    print(f"Rows After  : {after_rows:,}")
    print(f"Rows Removed: {removed:,}")
    