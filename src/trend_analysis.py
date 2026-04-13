def calculate_trends(df):
    df['year'] = df['date'].dt.year

    yearly_temp = df.groupby('year')['temperature'].mean()
    yearly_rain = df.groupby('year')['rainfall'].mean()

    print("✅ Trend Analysis Completed")

    return yearly_temp, yearly_rain