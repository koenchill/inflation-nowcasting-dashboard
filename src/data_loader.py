import pandas as pd


def load_data(path):
    df = pd.read_csv(path)
    df.columns = [col.strip().lower() for col in df.columns]

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
        df = df.sort_values("date")
    
    return df

def save_processed_data(df, output_path):
    df.to_csv(output_path, index=False)