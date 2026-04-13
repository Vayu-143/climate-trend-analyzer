import matplotlib.pyplot as plt
import os

def plot_trends(yearly_temp, yearly_rain):
    # ✅ Ensure folder exists
    os.makedirs("outputs/graphs", exist_ok=True)

    plt.figure()
    yearly_temp.plot(title="Yearly Temperature Trend")
    plt.savefig("outputs/graphs/temperature_trend.png")
    plt.close()

    plt.figure()
    yearly_rain.plot(title="Yearly Rainfall Trend")
    plt.savefig("outputs/graphs/rainfall_trend.png")
    plt.close()

    print("✅ Trend graphs saved")


def plot_anomalies(df, anomalies):
    # ✅ Ensure folder exists
    os.makedirs("outputs/graphs", exist_ok=True)

    plt.figure()
    plt.plot(df['date'], df['temperature'], label='Temperature')

    plt.scatter(
        anomalies['date'],
        anomalies['temperature'],
        color='red',
        label='Anomalies'
    )

    plt.legend()
    plt.title("Temperature Anomaly Detection")

    plt.savefig("outputs/graphs/anomalies.png")
    plt.close()

    print("✅ Anomaly graph saved")