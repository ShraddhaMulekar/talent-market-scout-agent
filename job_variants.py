def generate_job_variants(job_role):
    """
    Generate related job titles for a hiring request.
    """

    role = job_role.lower().strip()

    job_variants = {
        "developer": [
            "Developer",
            "Software Developer",
            "Python Developer",
            "Frontend Developer",
            "Backend Developer",
            "Full Stack Developer"
        ],

        "data analyst": [
            "Data Analyst",
            "Business Analyst",
            "Junior Data Analyst",
            "SQL Analyst"
        ],

        "ai engineer": [
            "AI Engineer",
            "Machine Learning Engineer",
            "Generative AI Engineer",
            "LLM Engineer"
        ]
    }

    return job_variants.get(role, [job_role])