def get_confidence(job_count):

    if job_count >= 20:
        return "High"

    elif job_count >= 10:
        return "Medium"

    else:
        return "Low"


def generate_market_insights(required_skills):

    insights = []

    for skill, count in required_skills:

        confidence = get_confidence(count)

        insight = {
            "insight": f"{skill} is required in {count} job postings.",
            "confidence": confidence,
            "job_count": count
        }

        insights.append(insight)

    return insights


sample_skills = [
    ("python", 25),
    ("react", 15),
    ("fastapi", 5)
]

result = generate_market_insights(sample_skills)

for insight in result:
    print(insight)