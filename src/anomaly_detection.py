def detect_anomalies(df):
    mean_temp = df['temperature'].mean()
    std_temp = df['temperature'].std()

    df['anomaly'] = df['temperature'].apply(
        lambda x: 1 if abs(x - mean_temp) > 2 * std_temp else 0
    )

    anomalies = df[df['anomaly'] == 1]

    print(f"✅ Anomalies detected: {len(anomalies)}")
    return anomalies