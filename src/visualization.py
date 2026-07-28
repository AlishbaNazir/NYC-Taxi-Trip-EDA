import os
import matplotlib.pyplot as plt
import seaborn as sns 

def plot_fare_distribution(df):
    """
    Create and save a histogram of taxi fare amounts.

    This visualization shows the distribution of fare amounts,
    helping identify common fare ranges and potential outliers.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """

    os.makedirs("images", exist_ok=True)

    # Keep only typical fares for visualization
    fare_data = df[
        (df["fare_amount"] >= 0) &
        (df["fare_amount"] <= 100)
    ]

    plt.figure(figsize=(10, 6))

    plt.hist(
        fare_data["fare_amount"],
        bins=50,
        edgecolor="black"
    )

    plt.title("Fare Amount Distribution")

    plt.xlabel("Fare Amount (£)")

    plt.ylabel("Number of Trips")

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig("images/fare_distribution.png")

    plt.close()

    print("✓ Fare distribution saved")

def plot_trip_distance_distribution(df):
    """
    Create and save a histogram of trip distances.

    This visualization illustrates how taxi trip distances
    are distributed across the dataset.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """

    distance = df[
        (df["trip_distance"] > 0) &
        (df["trip_distance"] <= 30)
    ]

    plt.figure(figsize=(10, 6))

    plt.hist(
        distance["trip_distance"],
        bins=50,
        edgecolor="black"
    )

    plt.title("Trip Distance Distribution")

    plt.xlabel("Distance (Miles)")

    plt.ylabel("Number of Trips")

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig("images/trip_distance_distribution.png")

    plt.close()

    print("✓ Trip distance distribution saved")

def plot_passenger_distribution(df):

    """
    Create and save a bar chart of passenger counts.

    This visualization displays the frequency of trips
    for each passenger count category.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """

    os.makedirs("images", exist_ok=True)

    passenger = df[
        (df["passenger_count"] >= 1) &
        (df["passenger_count"] <= 6)
    ]

    counts = (
        passenger["passenger_count"]
        .value_counts()
        .sort_index()
    )

    plt.figure(figsize=(8,5))

    plt.bar(
        counts.index.astype(str),
        counts.values
    )

    plt.title("Passenger Count Distribution")

    plt.xlabel("Passengers")

    plt.ylabel("Number of Trips")

    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig("images/passenger_distribution.png")

    plt.close()

    print("✓ Passenger distribution saved")

def plot_trips_by_hour(df):

    """
    Create and save a bar chart showing the number of trips
    for each hour of the day.

    This visualization helps identify peak and off-peak
    demand periods.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    hours = (
        df["tpep_pickup_datetime"]
        .dt.hour
        .value_counts()
        .sort_index()
    )

    plt.figure(figsize=(10,5))

    plt.plot(
        hours.index,
        hours.values,
        marker="o"
    )

    plt.title("Trips by Pickup Hour")

    plt.xlabel("Hour of Day")

    plt.ylabel("Number of Trips")

    plt.xticks(range(24))

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig("images/trips_by_hour.png")

    plt.close()

    print("✓ Trips by hour saved")

def plot_trips_by_day(df):
    """
    Create and save a bar chart showing the number of trips
    for each day of the week.

    This visualization highlights weekly travel patterns.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    days = (
        df["tpep_pickup_datetime"]
        .dt.day_name()
    )

    order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    counts = days.value_counts().reindex(order)

    plt.figure(figsize=(10,5))

    plt.bar(
        counts.index,
        counts.values
    )

    plt.title("Trips by Day of Week")

    plt.xlabel("Day")

    plt.ylabel("Number of Trips")

    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig("images/trips_by_day.png")

    plt.close()

    print("✓ Trips by day saved")

def plot_average_fare_by_passenger(df):
    """
    Create and save a bar chart showing the average fare
    for each passenger count.

    This visualization compares fare amounts across
    different passenger group sizes.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    avg_fare = (
        df[
            (df["passenger_count"] >= 1) &
            (df["passenger_count"] <= 6)
        ]
        .groupby("passenger_count")["fare_amount"]
        .mean()
    )

    plt.figure(figsize=(8,5))

    plt.bar(
        avg_fare.index.astype(str),
        avg_fare.values
    )

    plt.title("Average Fare by Passenger Count")

    plt.xlabel("Passengers")

    plt.ylabel("Average Fare (£)")

    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig("images/average_fare_by_passenger.png")

    plt.close()

    print("✓ Average fare chart saved")

def plot_payment_types(df):
    """
    Create and save a pie chart showing the distribution
    of taxi payment methods.

    This visualization compares the frequency of each
    payment type used by passengers.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    payment_map = {
        0: "Flex Fare",
        1: "Credit Card",
        2: "Cash",
        3: "No Charge",
        4: "Dispute",
        5: "Unknown",
        6: "Voided"
    }

    counts = (
        df["payment_type"]
        .map(payment_map)
        .value_counts()
    )

    plt.figure(figsize=(8,6))

    plt.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.75,
        labeldistance=1.15
    )

    plt.title("Payment Type Distribution")

    plt.tight_layout()

    plt.savefig("images/payment_type_distribution.png")

    plt.close()

    print("✓ Payment type chart saved")

def plot_top_pickup_locations(pickup_df):
    """
    Create and save a bar chart of the busiest pickup locations.

    This visualization displays the top pickup zones
    based on trip count.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(10,6))

    plt.barh(
        pickup_df["Zone"],
        pickup_df["Trips"]
    )

    plt.title("Top 10 Pickup Locations")
    plt.xlabel("Number of Trips")
    plt.ylabel("Taxi Zone")

    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig("images/top_pickup_locations.png")

    plt.close()

    print("✓ Top pickup locations saved")

def plot_top_dropoff_locations(dropoff_df):
    
    """
    Create and save a bar chart of the busiest drop-off locations.

    This visualization displays the top destination zones
    based on trip count.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)
    plt.figure(figsize=(10,6))

    plt.barh(
        dropoff_df["Zone"],
        dropoff_df["Trips"]
    )

    plt.title("Top 10 Dropoff Locations")
    plt.xlabel("Number of Trips")
    plt.ylabel("Taxi Zone")

    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig("images/top_dropoff_locations.png")

    plt.close()

    print("✓ Top dropoff locations saved")

def plot_correlation_heatmap(corr):
    """
    Create and save a correlation heatmap.

    This visualization displays the relationships between
    selected numerical variables using Pearson correlation
    coefficients.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(12,10))

    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("images/correlation_heatmap.png")

    plt.close()

    print("✓ Correlation heatmap saved")

def plot_trip_duration_distribution(df):
    """
    Create and save a histogram of trip durations.

    This visualization shows the distribution of trip
    durations after removing extremely long trips for
    improved readability.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    # Filter only for visualization
    duration = df[
        (df["trip_duration_minutes"] > 0) &
        (df["trip_duration_minutes"] <= 120)
    ]["trip_duration_minutes"]

    plt.figure(figsize=(10,6))

    plt.hist(duration, bins=50)

    plt.title("Trip Duration Distribution (0–120 Minutes)")
    plt.xlabel("Trip Duration (Minutes)")
    plt.ylabel("Number of Trips")

    plt.tight_layout()

    plt.savefig("images/trip_duration_distribution.png")

    plt.close()

    print("✓ Trip duration distribution saved")

def plot_weekday_weekend_fare(result):

    import matplotlib.pyplot as plt
    import os

    os.makedirs("images", exist_ok=True)

    labels = ["Weekday", "Weekend"]
    values = [
        result["weekday_avg"],
        result["weekend_avg"]
    ]

    plt.figure(figsize=(6,5))

    plt.bar(labels, values)

    plt.title("Average Fare: Weekday vs Weekend")
    plt.ylabel("Average Fare")

    plt.tight_layout()

    plt.savefig("images/weekday_vs_weekend_fare.png")

    plt.close()

    print("✓ Weekday vs Weekend fare chart saved")

def plot_tip_rate_by_payment(tip_summary):
    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(8,5))

    plt.bar(
        tip_summary.index.astype(str),
        tip_summary["Average_Tip_Rate"]
    )

    plt.title("Average Tip Rate by Payment Type")
    plt.xlabel("Payment Type")
    plt.ylabel("Average Tip Rate (%)")

    plt.tight_layout()

    plt.savefig("images/tip_rate_by_payment.png")

    plt.close()

    print("✓ Tip rate by payment type chart saved")

def plot_average_trip_duration_by_day(duration_summary):
    """
    Create and save a bar chart of average trip duration
    for each day of the week.

    This visualization compares how average travel time
    varies across different weekdays.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(9,5))

    plt.bar(
        duration_summary.index,
        duration_summary.values
    )

    plt.title("Average Trip Duration by Day of Week")
    plt.xlabel("Day")
    plt.ylabel("Average Duration (Minutes)")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("images/average_trip_duration_by_day.png")

    plt.close()

    print("✓ Average trip duration by day chart saved")

def plot_fare_per_mile(summary):
    """
    Create and save a bar chart comparing average fare
    per mile for short and long trips.

    Trips are divided into two groups: under 2 miles
    and 2 miles or more.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        None
    """
    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(6,5))

    plt.bar(
        summary.index,
        summary["Average_Fare_Per_Mile"]
    )

    plt.title("Average Fare per Mile")
    plt.ylabel("Fare per Mile")

    plt.tight_layout()

    plt.savefig("images/fare_per_mile_comparison.png")

    plt.close()

    print("✓ Fare per mile comparison saved")