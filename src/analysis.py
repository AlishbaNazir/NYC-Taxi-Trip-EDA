import pandas as pd
def dataset_summary(df):
    """
     Generate summary statistics for the cleaned taxi dataset.

    This function calculates key metrics such as the total number
    of trips, average fare, average trip distance, average tip,
    and other descriptive statistics. The summary is returned as
    a dictionary for use in report generation.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Return a dictionary containing dataset statistics.
    """

    summary = {
        "Rows": len(df),
        "Columns": len(df.columns),
        "Average Fare": round(df["fare_amount"].mean(), 2),
        "Average Distance": round(df["trip_distance"].mean(), 2),
        "Average Passengers": round(df["passenger_count"].mean(), 2),
        "Maximum Fare": round(df["fare_amount"].max(), 2),
        "Minimum Fare": round(df["fare_amount"].min(), 2),
    }

    return summary

def payment_type_summary(df):
    """
     Analyse the distribution of taxi payment methods.

    This function calculates the frequency of each payment type
    and prints the results for exploratory analysis.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Return payment type counts.
    """

    payment_map = {
        0: "Flex Fare",
        1: "Credit Card",
        2: "Cash",
        3: "No Charge",
        4: "Dispute",
        5: "Unknown",
        6: "Voided Trip"
    }

    payment_counts = (
        df["payment_type"]
        .map(payment_map)
        .value_counts()
    )

    return payment_counts

LOOKUP_FILE = "data/lookup/taxi_zone_lookup.csv"
def load_zone_lookup():
    return pd.read_csv(LOOKUP_FILE)

def top_pickup_locations(df, top_n=10):

    """
    Identify the top pickup locations based on trip count.

    The function counts the number of trips originating from
    each pickup location and displays the ten busiest locations.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        pickup
    """
    lookup = load_zone_lookup()

    pickup = (
        df["PULocationID"]
        .value_counts()
        .head(top_n)
        .reset_index()
    )

    pickup.columns = ["LocationID", "Trips"]

    pickup = pickup.merge(
        lookup[["LocationID", "Zone"]],
        on="LocationID",
        how="left"
    )

    return pickup


def top_dropoff_locations(df, top_n=10):
    """
    Identify the top drop-off locations based on trip count.

    The function counts the number of trips ending at each
    drop-off location and displays the ten busiest destinations.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        dropoff
    """
    lookup = load_zone_lookup()

    dropoff =(
        df["DOLocationID"]
        .value_counts()
        .head(top_n)
        .reset_index()
    )

    dropoff.columns = ["LocationID", "Trips"]

    dropoff = dropoff.merge(
        lookup[["LocationID", "Zone"]],
        on = "LocationID",
        how="left"
    )
    
    return dropoff

def correlation_matrix(df):
    """
    Compute the correlation matrix for numerical features.

    The function calculates Pearson correlation coefficients
    between selected numerical variables and prints the
    resulting correlation matrix.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        pandas.DataFrame: Correlation matrix of numerical features.
    """

    print("\n========== CORRELATION MATRIX ==========")

    numeric_cols = [
        "trip_distance",
        "fare_amount",
        "tip_amount",
        "tolls_amount",
        "total_amount",
        "trip_duration_minutes",
        "Airport_fee",
        "extra",
        "mta_tax",
    ]

    corr = df[numeric_cols].corr()

    print(corr)

    return corr

def add_trip_duration(df):
    """
     Create a new feature representing the trip duration in minutes.

    The duration is calculated as the difference between the
    drop-off and pickup timestamps.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        pandas.DataFrame: Dataset with a new
        'trip_duration_minutes' column.
    """

    df = df.copy()

    df["trip_duration_minutes"] = (
        df["tpep_dropoff_datetime"] -
        df["tpep_pickup_datetime"]
    ).dt.total_seconds() / 60

    print("\n✓ Trip duration column created.")

    return df

def trip_duration_summary(df):
    """
     Display summary statistics for trip durations.

    This function prints descriptive statistics such as the
    minimum, maximum, mean, median, and quartiles for the
    trip duration feature.

    Parameters:
        df (pandas.DataFrame): Dataset containing the
        'trip_duration_minutes' column.

    Returns:
        trip_duration_minutes.describe()
    """

    print("\n========== TRIP DURATION SUMMARY ==========")

    print(df["trip_duration_minutes"].describe())

    return df["trip_duration_minutes"].describe()

def longest_trips(df, top_n=10):

    """
    Display the longest taxi trips based on trip duration.

    The function sorts the dataset in descending order of trip
    duration and prints the top longest trips.

    Parameters:
        df (pandas.DataFrame): Taxi dataset.

    Returns:
        None
    """

    longest = (
        df[
            [
                "trip_duration_minutes",
                "trip_distance",
                "fare_amount",
                "tip_amount",
                "total_amount"
            ]
        ]
        .sort_values(
            by="trip_duration_minutes",
            ascending=False
        )
        .head(top_n)
    )

    return longest

def trip_duration_outliers(df):
    """
    Count trips longer than 2 hours.
    """

    outliers = df[df["trip_duration_minutes"] > 120]

    print("\n========== LONG TRIPS (>120 Minutes) ==========")
    print(f"Number of trips: {len(outliers):,}")

    return outliers
