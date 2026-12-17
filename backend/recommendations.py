def make_recommendations(missing_skills):
    suggestions = []
    for skill in missing_skills:
        suggestions.append(
            f"If you have this skill, add a truthful example of {skill} to your resume; "
            f"otherwise, learn it and build a small project before listing it."
        )
    if not suggestions:
        suggestions.append("Your detected skills cover the listed job skills. Add measurable project outcomes to strengthen your resume.")
    suggestions.append("Tailor your project descriptions to the responsibilities in the job description.")
    suggestions.append("Use clear headings, consistent formatting, and concise bullet points.")
    return suggestions
