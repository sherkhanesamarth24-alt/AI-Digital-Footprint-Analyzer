def check_privacy_awareness(df):

    suggestions = []

    websites = df["website"].dropna().unique().tolist()

    if websites:
        suggestions.append(
            f"Your dataset contains activity from {len(websites)} unique websites."
        )

    social_sites = ["facebook.com", "instagram.com", "x.com", "twitter.com"]

    if any(site in websites for site in social_sites):
        suggestions.append(
            "Review privacy and data-sharing settings on your social media accounts."
        )

    if "google.com" in websites:
        suggestions.append(
            "Review your Google account activity and privacy settings."
        )

    suggestions.append(
        "Use strong, unique passwords for your online accounts."
    )

    suggestions.append(
        "Avoid sharing personal information on unfamiliar websites."
    )

    suggestions.append(
        "Review browser cookies and website permissions regularly."
    )

    return suggestions