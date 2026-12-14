from collections import Counter


def analyze_required_skills(jobs):

    skill_counts = Counter()

    for job in jobs:
        description = job.get("description", "").lower()

        skills = [
            "python",
            "javascript",
            "react",
            "node.js",
            "fastapi",
            "mongodb",
            "sql",
            "django"
        ]

        for skill in skills:
            if skill in description:
                skill_counts[skill] += 1

    return skill_counts.most_common(10)