from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_temperature(df):
    df['year'] = df['date'].dt.year

    yearly = df.groupby('year')['temperature'].mean().reset_index()

    X = yearly['year'].values.reshape(-1, 1)
    y = yearly['temperature'].values

    model = LinearRegression()
    model.fit(X, y)

    future_years = np.array(
        range(yearly['year'].max() + 1, yearly['year'].max() + 6)
    ).reshape(-1, 1)

    predictions = model.predict(future_years)

    print("✅ Forecasting Completed")

    return future_years, predictions