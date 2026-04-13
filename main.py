# main.py

from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.trend_analysis import calculate_trends
from src.anomaly_detection import detect_anomalies
from src.forecasting import forecast_temperature
from src.visualization import plot_trends, plot_anomalies

import pandas as pd
import numpy as np


# ✅ Generate Synthetic Climate Data
def generate_data():
    dates = pd.date_range(start='2000-01-01', end='2020-12-31', freq='ME')

    data = pd.DataFrame({
        'date': dates,
        'temperature': np.random.normal(25, 5, len(dates)),
        'rainfall': np.random.normal(100, 20, len(dates))
    })

    # Add seasonality (important for realism)
    data['month'] = data['date'].dt.month
    data['temperature'] += data['month'].apply(lambda x: 5 if x in [4,5,6] else -3 if x in [12,1,2] else 0)

    data.to_csv("data/raw/climate_data.csv", index=False)
    print("Synthetic dataset created!")


# ---------------- MAIN FLOW ---------------- #

# Step 1: Generate dataset
generate_data()

# Step 2: Load data
df = load_data("data/raw/climate_data.csv")

# Step 3: Preprocess
df = preprocess_data(df)

# Step 4: Trend Analysis
yearly_temp, yearly_rain = calculate_trends(df)

# Step 5: Anomaly Detection
anomalies = detect_anomalies(df)

# Step 6: Forecasting
future_years, predictions = forecast_temperature(df)

# Step 7: Visualization
plot_trends(yearly_temp, yearly_rain)
plot_anomalies(df, anomalies)

print("\n✅ PROJECT EXECUTED SUCCESSFULLY")