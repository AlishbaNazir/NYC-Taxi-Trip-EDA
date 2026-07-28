import pandas as pd
from scipy.stats import ttest_ind

def peak_vs_slowest_hour(df):
    """
    Analyse taxi demand by hour of the day.

    This function identifies the busiest and slowest hours based
    on the number of trips and calculates the ratio between peak
    demand and the lowest demand hour.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        peak hour , slow hour 
    """

    # Extract hour from pickup time
    hourly_trips = (
        df["tpep_pickup_datetime"]
        .dt.hour
        .value_counts()
        .sort_index()
    )

    peak_hour = hourly_trips.idxmax()
    peak_trips = hourly_trips.max()

    slow_hour = hourly_trips.idxmin()
    slow_trips = hourly_trips.min()

    ratio = peak_trips / slow_trips

    print("\n========== PEAK DEMAND ANALYSIS ==========")

    print(f"Peak Hour      : {peak_hour:02d}:00")
    print(f"Trips          : {peak_trips:,}")

    print()

    print(f"Slowest Hour   : {slow_hour:02d}:00")
    print(f"Trips          : {slow_trips:,}")

    print()

    print(f"Peak demand is {ratio:.2f}x higher than the slowest hour.")

    return {
        "peak_hour": peak_hour,
        "peak_trips": peak_trips,
        "slow_hour": slow_hour,
        "slow_trips": slow_trips,
        "ratio": ratio
    }

def weekday_vs_weekend_fare(df):
    """
    Compare average taxi fares between weekdays and weekends.

    This function calculates the average fare for weekday and
    weekend trips and performs an independent t-test to determine
    whether the difference is statistically significant.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        weekday , weeked fare 
    """

    temp_df = df.copy()

    # Extract day name
    temp_df["day_name"] = temp_df["tpep_pickup_datetime"].dt.day_name()

    # Create weekend flag
    temp_df["is_weekend"] = temp_df["day_name"].isin(
        ["Saturday", "Sunday"]
    )

    weekday = temp_df[temp_df["is_weekend"] == False]["fare_amount"]

    weekend = temp_df[temp_df["is_weekend"] == True]["fare_amount"]

    weekday_avg = weekday.mean()
    weekend_avg = weekend.mean()

    difference = weekend_avg - weekday_avg

    # Independent t-test
    t_stat, p_value = ttest_ind(
        weekday,
        weekend,
        equal_var=False
    )

    print("\n========== WEEKDAY VS WEEKEND FARE ==========")

    print(f"Weekday Average Fare : £{weekday_avg:.2f}")
    print(f"Weekend Average Fare : £{weekend_avg:.2f}")
    print(f"Difference           : £{difference:.2f}")

    print(f"\nP-value: {p_value:.6f}")

    if p_value < 0.05:
        print("Result: The difference is statistically significant.")
    else:
        print("Result: The difference is NOT statistically significant.")

    return {
        "weekday_avg": weekday_avg,
        "weekend_avg": weekend_avg,
        "difference": difference,
        "p_value": p_value
    }

def payment_tip_rate(df):
    """
    Analyse average tip rates for different payment methods.

    This function calculates the average tip rate for each
    payment type, determines its share of total trips, and
    identifies the payment method with the highest average tip.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        tip summary
    """

    temp_df = df.copy()
    #converting the numeric into readable labels 
    payment_mapping = {
    0: "Flex Fare",
    1: "Credit Card",
    2: "Cash",
    3: "No Charge",
    4: "Dispute"
    }

    temp_df["payment_type"] = temp_df["payment_type"].map(payment_mapping)


    # Avoid division by zero
    temp_df = temp_df[temp_df["fare_amount"] > 0]

    # Calculate tip rate (%)
    temp_df["tip_rate"] = (
        temp_df["tip_amount"] / temp_df["fare_amount"]
    ) * 100

    # Average tip rate by payment type
    tip_summary = (
        temp_df.groupby("payment_type")
        .agg(
            Average_Tip_Rate=("tip_rate", "mean"),
            Trips=("payment_type", "count")
        )
        .sort_values("Average_Tip_Rate", ascending=False)
    )

    total_trips = len(temp_df)

    tip_summary["Trip_Share (%)"] = (
        tip_summary["Trips"] / total_trips * 100
    )

    top_payment = tip_summary.iloc[0]

    print("\n========== PAYMENT TYPE TIP ANALYSIS ==========")
    print(tip_summary)

    print("\nHighest Average Tip Rate")
    print(f"Payment Type : {tip_summary.index[0]}")
    print(f"Average Tip Rate : {top_payment['Average_Tip_Rate']:.2f}%")
    print(f"Trip Share : {top_payment['Trip_Share (%)']:.2f}%")

    return tip_summary

def average_trip_duration_by_day(df):
    """
    Calculate the average trip duration for each day of the week.

    This function groups trips by weekday, computes the average
    trip duration, and identifies the days with the longest and
    shortest average trips.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        duration summary
    """

    temp_df = df.copy()

    # Create day name
    temp_df["day_name"] = temp_df["tpep_pickup_datetime"].dt.day_name()

    # Ensure correct weekday order
    day_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    duration_summary = (
        temp_df.groupby("day_name")["trip_duration_minutes"]
        .mean()
        .reindex(day_order)
        .round(2)
    )

    print("\n========== AVERAGE TRIP DURATION BY DAY ==========")
    print(duration_summary)

    longest_day = duration_summary.idxmax()
    shortest_day = duration_summary.idxmin()

    print(f"\nLongest Average Trips : {longest_day} ({duration_summary.max():.2f} minutes)")
    print(f"Shortest Average Trips: {shortest_day} ({duration_summary.min():.2f} minutes)")

    return duration_summary

def fare_per_mile_analysis(df):
    """
    Compare fare-per-mile between short and long taxi trips.

    Trips are divided into two groups: under 2 miles and
    2 miles or more. The function calculates the average
    fare per mile and the percentage share of trips in
    each distance category.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        summary
    """

    temp_df = df.copy()

    # Remove zero-distance trips to avoid division by zero
    temp_df = temp_df[temp_df["trip_distance"] > 0]

    # Create fare per mile
    temp_df["fare_per_mile"] = (
        temp_df["fare_amount"] /
        temp_df["trip_distance"]
    )

    # Create distance groups
    temp_df["distance_group"] = temp_df["trip_distance"].apply(
        lambda x: "Under 2 Miles" if x < 2 else "2+ Miles"
    )

    summary = (
        temp_df.groupby("distance_group")
        .agg(
            Average_Fare_Per_Mile=("fare_per_mile", "mean"),
            Trips=("distance_group", "count")
        )
    )

    total_trips = len(temp_df)

    summary["Trip Share (%)"] = (
        summary["Trips"] / total_trips * 100
    )

    print("\n========== FARE PER MILE ANALYSIS ==========")
    print(summary)

    return summary
    