from src.utils import load_dataset
from src.data_cleaning import( 
  dataset_overview,
  remove_duplicates,
  analyze_missing_values, 
  inspect_missing_rows,
  check_negative_values,
  check_zero_passengers,
  check_invalid_timestamps,
  inspect_invalid_timestamps,
  inspect_negative_fares,
  inspect_zero_passengers,
  remove_invalid_timestamps,
  handle_missing_values,
  verify_missing_values,
  fare_summary,
  detect_fare_outliers,
  save_cleaned_data,
  )
from src.visualization import  (
    plot_fare_distribution,
    plot_trip_distance_distribution,
    plot_passenger_distribution,
    plot_trips_by_hour,
    plot_trips_by_day,
    plot_average_fare_by_passenger,
    plot_payment_types,
    plot_top_pickup_locations,
    plot_top_dropoff_locations,
    plot_correlation_heatmap,
    plot_trip_duration_distribution,
    plot_weekday_weekend_fare,
    plot_tip_rate_by_payment,
    plot_average_trip_duration_by_day,
    plot_fare_per_mile,
     )
from src.analysis import (
    dataset_summary,
    payment_type_summary,
    top_pickup_locations,
    top_dropoff_locations,
    correlation_matrix,
    add_trip_duration,
    trip_duration_summary,
    longest_trips,
    trip_duration_outliers,
    )
from src.report import generate_report
from src.business_analysis import(
    peak_vs_slowest_hour,
    weekday_vs_weekend_fare,
    payment_tip_rate,
    average_trip_duration_by_day,
    fare_per_mile_analysis,)
#file path
RAW_FILE = "data/raw/yellow_tripdata_2025-03.parquet"

CLEAN_FILE = "data/processed/cleaned_taxi_data.parquet"

def run_cleaning_pipeline():
    """
    Execute the complete data cleaning pipeline.

    This function applies all preprocessing steps, including
    duplicate removal, invalid timestamp removal, missing value
    handling, and data validation.

    Parameters:
        df (pandas.DataFrame): Raw taxi dataset.

    Returns:
        None.
    """
    df = load_dataset(RAW_FILE)

    dataset_overview(df)

    df = remove_duplicates(df)

    df = remove_invalid_timestamps(df)

    df = handle_missing_values(df)

   # verify_missing_values(df)
    #analyze_missing_values(df)
    #inspect_missing_rows(df)
    #check_negative_values(df)
    #check_zero_passengers(df)
    #check_invalid_timestamps(df)
    #inspect_invalid_timestamps(df)
    #inspect_negative_fares(df)
    #inspect_zero_passengers(df)
    #outliers = detect_fare_outliers(df)
    #fare_summary(df)
    save_cleaned_data(df)

def run_analysis_pipeline():
    """
    Execute the exploratory data analysis pipeline.

    This function performs descriptive analysis, business
    analysis, feature engineering, and visualization generation.

    Parameters:
        df (pandas.DataFrame): Cleaned taxi dataset.

    Returns:
        dict: Summary statistics generated during the analysis.
    """
    df = load_dataset(CLEAN_FILE)

    payment_summary = payment_type_summary(df)

    #print("\n========== PAYMENT TYPES ==========")
    #print(payment_summary)

    pickup = top_pickup_locations(df)
    dropoff = top_dropoff_locations(df)
    #print("\n========== TOP 10 PICKUP LOCATIONS ==========")
   # print(pickup)
   # print("\n========== TOP 10 DROPOFF LOCATIONS ==========")
   # print(dropoff)
   #new column
    df = add_trip_duration(df)

    trip_duration_summary(df)

    #print("\n========== LONGEST TRIPS ==========")
    #print(longest_trips(df))
    trip_duration_outliers(df)
    corr = correlation_matrix(df)
    peak_vs_slowest_hour(df)
    fare_result = weekday_vs_weekend_fare(df)
    tip_summary = payment_tip_rate(df)
    duration_summary = average_trip_duration_by_day(df)
    fare_summary = fare_per_mile_analysis(df)

    #visualization
    plot_fare_distribution(df)
    plot_trip_distance_distribution(df)
    plot_passenger_distribution(df)
    plot_trips_by_hour(df)
    plot_trips_by_day(df)
    plot_average_fare_by_passenger(df)
    plot_payment_types(df)
    plot_top_pickup_locations(pickup)
    plot_top_dropoff_locations(dropoff)
    plot_correlation_heatmap(corr)
    plot_trip_duration_distribution(df)
    plot_weekday_weekend_fare(fare_result)
    plot_tip_rate_by_payment(tip_summary)
    plot_average_trip_duration_by_day(duration_summary)
    plot_fare_per_mile(fare_summary)


    summary = dataset_summary(df)
    generate_report(summary)
    

