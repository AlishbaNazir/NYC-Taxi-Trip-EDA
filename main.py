import os 
import pandas as pd  
from src.utils import load_dataset
from src.pipeline import(
  run_cleaning_pipeline,
  run_analysis_pipeline,)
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
    plot_average_fare_by_passenger,)
from src.analysis import dataset_summary
from src.report import generate_report

#file path
RAW_FILE = "data/raw/yellow_tripdata_2025-03.parquet"
CLEAN_FILE = "data/processed/cleaned_taxi_data.parquet"

def main():
    """
    Execute the complete NYC Taxi Data Analysis pipeline.

    Workflow:
        1. Load cleaned dataset.
        2. Perform exploratory data analysis.
        3. Run business analyses.
        4. Generate visualizations.
        5. Create summary report.

    Returns:
        None
    """
    #Run only the first time
    # run_cleaning_pipeline()
    # Run every time
    run_analysis_pipeline()

if __name__ == "__main__":
    main()
