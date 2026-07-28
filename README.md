# NYC-Taxi-Trip-EDA
# NYC Yellow Taxi Data Analysis (March 2025)

![Python](https://img.shields.io/badge/Python-3.12-blue)

![Pandas](https://img.shields.io/badge/Pandas-EDA-success)

![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)

![License](https://img.shields.io/badge/License-MIT-green)
## Project Overview

This project performs an end-to-end Exploratory Data Analysis (EDA) on the NYC Yellow Taxi Trip Records for March 2025.

The project includes:

- Data cleaning
- Missing value handling
- Feature engineering
- Exploratory data analysis (EDA)
- Business insight generation
- Automated report generation
- Professional visualizations

The analysis was built using Python and follows a modular data analysis pipeline.

---

# Dataset

NYC Taxi & Limousine Commission (TLC)

Dataset:
Yellow Taxi Trip Records – March 2025

---

# Project Structure

```
nyc-taxi-eda-mar2025/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── images/
│
├── reports/
│
├── src/
│   ├── analysis.py
│   ├── business_analysis.py
│   ├── data_cleaning.py
│   ├── pipeline.py
│   ├── report.py
│   ├── utils.py
│   └── visualization.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- SciPy
- PyArrow

---

# Data Cleaning

The cleaning pipeline includes:

- Duplicate removal
- Invalid timestamp removal
- Missing value handling
- Outlier detection
- Data validation
- Processed dataset export

---

# Feature Engineering

Created additional features including:

- Trip Duration (minutes)
- Day of Week
- Tip Rate
- Fare per Mile
- Distance Groups

---

# Exploratory Data Analysis

The project includes visualizations for:

- Fare Distribution
- Trip Distance Distribution
- Passenger Count Distribution
- Trips by Hour
- Trips by Day
- Average Fare by Passenger Count
- Payment Type Distribution
- Top Pickup Locations
- Top Drop-off Locations
- Correlation Heatmap
- Trip Duration Distribution
- Average Trip Duration by Day
- Fare per Mile Comparison

---

# Business Questions Answered

## 1. Peak Demand Hour vs Slowest Hour

- Peak Hour: **18:00**
- Slowest Hour: **04:00**
- Peak demand is **9.04× higher** than the slowest hour.

---

## 2. Weekend vs Weekday Average Fare

- Weekday Average Fare: **£17.85**
- Weekend Average Fare: **£17.71**
- Difference: **£0.14**
- Welch's t-test indicates the difference is statistically significant (p < 0.05).

---

## 3. Highest Average Tip Rate

- Payment Type: **Credit Card**
- Average Tip Rate: **26.25%**
- Share of Trips: **68.72%**

---

## 4. Average Trip Duration by Day

- Longest Average Trips: **Thursday (16.62 minutes)**
- Shortest Average Trips: **Sunday (15.06 minutes)**

---

## 5. Trips Under 2 Miles

- Trips under 2 miles: **53.63%**
- Average Fare per Mile:
  - Under 2 miles: **£23.41**
  - 2 miles or more: **£5.33**

Short trips have a substantially higher fare per mile due to minimum fares and fixed taxi charges.

---

# How to Run

Clone the repository

```bash
git clone <repository-url>
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
python main.py
```

---

# Future Improvements

- Interactive dashboards using Plotly or Power BI
- Machine Learning demand forecasting
- Trip fare prediction
- Geographic hotspot analysis
- Time-series forecasting
