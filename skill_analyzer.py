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

sample_jobs = [
    {"description": "Python React FastAPI"},
    {"description": "Python JavaScript React"},
    {"description": "Python MongoDB FastAPI"}
]

result = analyze_required_skills(sample_jobs)

print("Required Skills:")

for skill, count in result:
    print(skill, ":", count)