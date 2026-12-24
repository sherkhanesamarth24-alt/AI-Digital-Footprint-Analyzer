
def generate_insights(analytics):

    insights = []

    total_visits = analytics["total_visits"]
    total_time = analytics["total_browsing_time_minutes"]
    unique_websites = analytics["unique_websites"]
    category_usage = analytics["category_usage_minutes"]

    # Total browsing activity
    insights.append(
        f"You visited {total_visits} websites or pages in this dataset."
    )

    # Unique websites
    insights.append(
        f"You used {unique_websites} unique websites."
    )

    # Browsing time
    insights.append(
        f"Your total recorded browsing time is {total_time} minutes."
    )

    # Most visited website
    most_visited = analytics["most_visited_website"]

    if most_visited:
        insights.append(
            f"Your most visited website is {most_visited}."
        )

    # Category analysis
    if category_usage:
        top_category = max(category_usage, key=category_usage.get)

        insights.append(
            f"Your highest recorded usage category is {top_category}."
        )

    # General privacy awareness
    insights.append(
        "Review website permissions and privacy settings regularly."
    )

    return insights
