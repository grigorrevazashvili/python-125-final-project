from consultations.services.psychomatrix import (
    build_digit_row,
    count_digits,
)
from consultations.services.thinking_type import determine_thinking_type


def get_recommendation_titles(date_of_birth):
    digits = build_digit_row(date_of_birth)
    counts = count_digits(digits)

    thinking_type = determine_thinking_type(date_of_birth)

    recommendations = []

    # Recommendations by thinking type
    if thinking_type == 1:
        recommendations.extend([
            "Embrace Positive Change",
            "Improve Communication Skills",
        ])
    elif thinking_type == 2:
        recommendations.extend([
            "Develop Leadership",
            "Expand Your Knowledge",
        ])
    elif thinking_type == 3:
        recommendations.extend([
            "Protect Your Personal Boundaries",
            "Focus on Health and Vitality",
        ])
    elif thinking_type == 4:
        recommendations.extend([
            "Strengthen Self-Discipline",
            "Take Responsibility for Your Life",
        ])
    elif thinking_type == 5:
        recommendations.extend([
            "Protect Your Personal Boundaries",
            "Improve Communication Skills",
        ])
    elif thinking_type == 6:
        recommendations.extend([
            "Strengthen Self-Discipline",
            "Take Responsibility for Your Life",
        ])

    # Recommendations by missing psychomatrix digits
    if counts[1] == 0:
        recommendations.append("Develop Leadership")

    if counts[2] == 0:
        recommendations.append("Protect Your Personal Boundaries")

    if counts[3] == 0:
        recommendations.append("Improve Communication Skills")

    if counts[4] == 0:
        recommendations.append("Focus on Health and Vitality")

    if counts[5] == 0:
        recommendations.append("Trust Your Intuition")

    if counts[6] == 0:
        recommendations.append("Strengthen Self-Discipline")

    if counts[7] == 0:
        recommendations.append("Embrace Positive Change")

    if counts[8] == 0:
        recommendations.append("Take Responsibility for Your Life")

    if counts[9] == 0:
        recommendations.append("Expand Your Knowledge")

    unique_recommendations = []

    for recommendation in recommendations:
        if recommendation not in unique_recommendations:
            unique_recommendations.append(recommendation)

    return unique_recommendations
