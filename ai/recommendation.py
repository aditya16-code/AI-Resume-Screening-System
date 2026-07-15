def generate_recommendation(result):

    score = result["overall"]

    missing = list(
        set(result["required_skills"]) -
        set(result["candidate_skills"])
    )

    if score >= 90:
        recommendation = "⭐⭐⭐⭐⭐ Highly Recommended"

    elif score >= 75:
        recommendation = "⭐⭐⭐⭐ Recommended"

    elif score >= 60:
        recommendation = "⭐⭐⭐ Consider for Interview"

    elif score >= 40:
        recommendation = "⭐⭐ Needs Improvement"

    else:
        recommendation = "❌ Not Recommended"

    strengths = result["candidate_skills"][:5]

    return {
        "recommendation": recommendation,
        "strengths": strengths,
        "missing": missing
    }