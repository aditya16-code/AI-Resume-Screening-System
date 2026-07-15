import re

SKILLS_DB = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "React",
    "Node.js",
    "HTML",
    "CSS",
    "SQL",
    "MySQL",
    "MongoDB",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure",
    "Linux",
    "Flask",
    "Django",
    "Spring Boot",
    "TensorFlow",
    "PyTorch",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "OpenCV",
    "NLP",
    "Pandas",
    "NumPy",
    "Scikit-learn"
]

def extract_skills(text):
    found = []

    text = text.lower()

    for skill in SKILLS_DB:
        if re.search(r"\b" + re.escape(skill.lower()) + r"\b", text):
            found.append(skill)

    return sorted(set(found))