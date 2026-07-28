import pandas as pd
def dataset_summary(df):
    """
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
    Return the busiest dropoff locations.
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
    Calculate correlation matrix for important numerical features.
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
    Create a trip duration column in minutes.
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
    Print summary statistics for trip duration.
    """

    print("\n========== TRIP DURATION SUMMARY ==========")

    print(df["trip_duration_minutes"].describe())

    return df["trip_duration_minutes"].describe()

def longest_trips(df, top_n=10):

    """
    Return the longest taxi trips.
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
