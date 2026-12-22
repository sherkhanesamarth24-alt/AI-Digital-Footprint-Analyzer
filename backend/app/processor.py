
import pandas as pd
from app.processor import clean_activity_data

def clean_activity_data(df: pd.DataFrame):

    # Create a copy of original data
    df = df.copy()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing important values
    required_columns = [
        "website",
        "visit_time",
        "duration_minutes"
    ]

    df = df.dropna(subset=required_columns)

    # Clean website names
    df["website"] = df["website"].astype(str).str.strip().str.lower()

    # Convert visit_time into datetime
    df["visit_time"] = pd.to_datetime(
        df["visit_time"],
        errors="coerce"
    )

    # Convert duration into numeric values
    df["duration_minutes"] = pd.to_numeric(
        df["duration_minutes"],
        errors="coerce"
    )

    # Remove invalid dates and durations
    df = df.dropna(
        subset=["visit_time", "duration_minutes"]
    )

    # Remove negative durations
    df = df[df["duration_minutes"] >= 0]

    return df.reset_index(drop=True)
