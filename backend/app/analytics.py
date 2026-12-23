
import pandas as pd


def analyze_website_usage(df: pd.DataFrame):

    total_visits = len(df)

    unique_websites = int(df["website"].nunique())

    total_time = float(df["duration_minutes"].sum())

    website_visits = (
        df["website"].value_counts().to_dict()
    )

    most_visited_website = (
        df["website"].value_counts().idxmax()
        if total_visits > 0
        else None
    )

    category_usage = {}

    if "category" in df.columns:
        category_usage = (
            df.groupby("category")["duration_minutes"]
            .sum()
            .to_dict()
        )

    return {
        "total_visits": total_visits,
        "unique_websites": unique_websites,
        "total_browsing_time_minutes": total_time,
        "most_visited_website": most_visited_website,
        "website_visits": website_visits,
        "category_usage_minutes": category_usage
    }
