import pandas as pd
from src.utils import log_step


def dataset_overview(df):
    """
    Print general information about the dataset.
    """

    print("\n========== DATASET SHAPE ==========")
    print(df.shape)

    print("\n========== DATA TYPES ==========")
    print(df.dtypes)

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== DUPLICATES ==========")
    print(df.duplicated().sum())

#remoivng duplicate rows 
def remove_duplicates(df):
    """
    Remove duplicate rows and report how many were removed.
    """

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    removed = before - after

    print("\n========== DUPLICATE REMOVAL ==========")
    print(f"Rows before: {before:,}")
    print(f"Rows after : {after:,}")
    print(f"Duplicates removed: {removed:,}")

    return df

# analysing the mising values 

def analyze_missing_values(df):
    """
    Analyze missing values in each column.
    """

    print("\n========== MISSING VALUE ANALYSIS ==========\n")

    total_rows = len(df)

    missing = df.isnull().sum()

    for column, count in missing.items():

        if count > 0:

            percentage = (count / total_rows) * 100

            print(f"{column}")
            print(f"Missing Values : {count:,}")
            print(f"Percentage     : {percentage:.2f}%")
            print("-" * 40)


#  inspecting the missing values         
def inspect_missing_rows(df):
    """
    Display sample rows containing missing values.
    """

    print("\n========== SAMPLE ROWS WITH MISSING VALUES ==========\n")

    missing_rows = df[df.isnull().any(axis=1)]

    print(f"Rows containing at least one missing value: {len(missing_rows):,}")

    print("\nFirst 10 rows with missing values:\n")

    print(missing_rows.head(10))

#checking negative values
def check_negative_values(df):
    """
    Check columns that should never contain negative values.
    """

    print("\n========== NEGATIVE VALUE CHECK ==========\n")

    columns_to_check = [
        "trip_distance",
        "fare_amount",
        "tip_amount",
        "tolls_amount",
        "total_amount"
    ]

    for column in columns_to_check:

        negative_count = (df[column] < 0).sum()

        print(f"{column}: {negative_count:,} negative values")

#checking zero passengers 
def check_zero_passengers(df):
    """
    Count trips where passenger_count equals zero.
    """

    print("\n========== ZERO PASSENGER CHECK ==========\n")

    zero_passengers = (df["passenger_count"] == 0).sum()

    print(f"Trips with zero passengers: {zero_passengers:,}")

# checking invalid timestamps 
def check_invalid_timestamps(df):
    """
    Find trips where dropoff happened before pickup.
    """

    print("\n========== INVALID TIMESTAMPS ==========\n")

    invalid = (
        df["tpep_dropoff_datetime"]
        < df["tpep_pickup_datetime"]
    ).sum()

    print(f"Invalid trips: {invalid:,}")


#inspecting the negative values 

def inspect_negative_fares(df):
    """
    Display sample rows with negative fares.
    """

    print("\n========== NEGATIVE FARES ==========\n")

    negative_fares = df[df["fare_amount"] < 0]

    print(f"Total negative fares: {len(negative_fares):,}")

    print(negative_fares.head(10))

# passenger count -=0
def inspect_zero_passengers(df):
    """
    Display sample rows where passenger_count is zero.
    """

    print("\n========== ZERO PASSENGER ROWS ==========\n")

    zero_passengers = df[df["passenger_count"] == 0]

    print(f"Total rows: {len(zero_passengers):,}")

    print(zero_passengers.head(10))


def inspect_invalid_timestamps(df):
    """
    Display trips where dropoff time is before pickup time.
    """

    print("\n========== INVALID TIMESTAMP ROWS ==========\n")

    invalid = df[
        df["tpep_dropoff_datetime"] < df["tpep_pickup_datetime"]
    ]

    print(f"Total invalid trips: {len(invalid):,}")

    print(invalid.head(10))

# duplicate removal 
def remove_duplicates(df):
    """
    Remove duplicate rows.
    """

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    log_step(
        "REMOVE DUPLICATES",
        before,
        after
    )

    return df

#handling the invalid timestamps 
def remove_invalid_timestamps(df):
    """
    Remove trips where dropoff is before pickup.
    """

    before = len(df)

    df = df[
        df["tpep_dropoff_datetime"]
        >=
        df["tpep_pickup_datetime"]
    ]

    after = len(df)

    log_step(
        "REMOVE INVALID TIMESTAMPS",
        before,
        after
    )

    return df

# handling missing values 
def handle_missing_values(df):
    """
    Handle missing values in the dataset.
    """

    before = len(df)

    # Passenger count
    df["passenger_count"] = df["passenger_count"].fillna(1)

    # Rate code
    df["RatecodeID"] = df["RatecodeID"].fillna(1)

    # Store and forward flag
    df["store_and_fwd_flag"] = df["store_and_fwd_flag"].fillna("N")

    # Congestion surcharge
    df["congestion_surcharge"] = df["congestion_surcharge"].fillna(0)

    # Airport fee
    df["Airport_fee"] = df["Airport_fee"].fillna(0)

    after = len(df)

    log_step(
        "HANDLE MISSING VALUES",
        before,
        after
    )

    return df

# verify the cleaning 
def verify_missing_values(df):
    """
    Verify that no missing values remain.
    """

    print("\n========== AFTER CLEANING ==========\n")

    print(df.isnull().sum())


def fare_summary(df):
    """
    Display summary statistics for fare_amount.
    """

    print("\n========== FARE SUMMARY ==========\n")

    print(df["fare_amount"].describe())

    print("\nMinimum Fare:", df["fare_amount"].min())
    print("Maximum Fare:", df["fare_amount"].max())

def detect_fare_outliers(df):
    """
    Detect outliers in fare_amount using the IQR method.
    """

    print("\n========== FARE OUTLIERS ==========\n")

    q1 = df["fare_amount"].quantile(0.25)
    q3 = df["fare_amount"].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    print(f"Q1           : {q1:.2f}")
    print(f"Q3           : {q3:.2f}")
    print(f"IQR          : {iqr:.2f}")
    print(f"Lower Bound  : {lower:.2f}")
    print(f"Upper Bound  : {upper:.2f}")

    outliers = df[
        (df["fare_amount"] < lower) |
        (df["fare_amount"] > upper)
    ]

    print(f"\nOutliers Found: {len(outliers):,}")

    return outliers

import os

def save_cleaned_data(df):
    """
    Save the cleaned dataset.
    """

    os.makedirs("data/processed", exist_ok=True)

    output_path = "data/processed/cleaned_taxi_data.parquet"

    df.to_parquet(output_path, index=False)

    print(f"\n✓ Cleaned dataset saved to:\n{output_path}")