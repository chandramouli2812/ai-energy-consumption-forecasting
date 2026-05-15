import pandas as pd


def preprocess_data(file_path):
    try:
        # Load CSV file
        df = pd.read_csv(file_path)

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Handle missing values
        df = df.ffill()
        df = df.bfill()

        # Convert column names to lowercase
        df.columns = [col.lower().strip() for col in df.columns]

        # Optional: Convert date column if exists
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"])

        return df

    except Exception as e:
        print(f"Error in preprocessing: {e}")
        return None