def preprocess_data(df):
    import pandas as pd

    # Convert date column
    df['date'] = pd.to_datetime(df['date'])

    # Sort values
    df = df.sort_values(by='date')

    # Handle missing values (UPDATED FIX)
    df = df.ffill()

    print("✅ Data Preprocessing Completed")
    return df