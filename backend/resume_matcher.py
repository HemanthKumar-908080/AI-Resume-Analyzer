def compare_skills(resume_skills, job_skills):
    """Calculate a transparent overlap score based on detected job skills."""
    resume_set = {s.lower() for s in resume_skills}
    job_map = {s.lower(): s for s in job_skills}

    matched = [job_map[s] for s in job_map if s in resume_set]
    missing = [job_map[s] for s in job_map if s not in resume_set]

    score = round((len(matched) / len(job_map)) * 100) if job_map else 0
    return {
        "match_percentage": score,
        "matched_skills": sorted(matched, key=str.lower),
        "missing_skills": sorted(missing, key=str.lower),
    }
