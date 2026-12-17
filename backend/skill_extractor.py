import re

# Starter skill dictionary. Extend it as your project grows.
SKILLS = [
    "Python", "Java", "C", "C++", "JavaScript", "HTML", "CSS",
    "SQL", "MySQL", "MongoDB", "SQLite", "Pandas", "NumPy",
    "Matplotlib", "Scikit-learn", "TensorFlow", "PyTorch",
    "Machine Learning", "Deep Learning", "Natural Language Processing",
    "NLP", "Artificial Intelligence", "Data Analysis", "Data Science",
    "Power BI", "Tableau", "Excel", "Git", "GitHub", "Linux",
    "Flask", "Django", "Streamlit", "React", "Node.js",
    "AWS", "Azure", "Google Cloud", "Docker", "Kubernetes",
    "REST API", "Communication", "Problem Solving"
]

def extract_skills(text):
    """Find known skills using case-insensitive whole-word/phrase matching."""
    found = []
    normalized = text.lower()
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9+#.])" + re.escape(skill.lower()) + r"(?![a-z0-9+#.])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found), key=str.lower)
