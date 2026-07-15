import re

# ------------------------------------
# Skill Database
# ------------------------------------
SKILLS_DB = [
    "Python","Java","C","C++","JavaScript","React","Node.js",
    "HTML","CSS","SQL","MySQL","MongoDB","Git","GitHub",
    "Docker","AWS","Azure","Linux","Flask","Django",
    "Spring Boot","Hibernate","REST API","TensorFlow",
    "PyTorch","Machine Learning","Deep Learning",
    "Artificial Intelligence","OpenCV","NLP",
    "Pandas","NumPy","Scikit-learn","Microservices",
    "Kubernetes"
]


def extract_skills(text):

    skills = []

    text_lower = text.lower()

    for skill in SKILLS_DB:

        if re.search(r"\b" + re.escape(skill.lower()) + r"\b", text_lower):
            skills.append(skill)

    return sorted(set(skills))


# ------------------------------------
# Education
# ------------------------------------
def extract_education(text):

    keywords = [
        "B.Tech",
        "Bachelor",
        "M.Tech",
        "Master",
        "BCA",
        "MCA",
        "Computer Science",
        "Information Technology"
    ]

    education = []

    for word in keywords:

        if word.lower() in text.lower():
            education.append(word)

    return education


# ------------------------------------
# Experience
# ------------------------------------
def extract_experience(text):

    pattern = r"(\d+)\s*(month|months|year|years)"

    return re.findall(pattern, text, flags=re.IGNORECASE)


# ------------------------------------
# Projects
# ------------------------------------
def extract_projects(text):

    projects = []

    keywords = [
        "Management System",
        "Portal",
        "Website",
        "Application",
        "System",
        "Platform"
    ]

    lines = text.split("\n")

    for line in lines:

        for key in keywords:

            if key.lower() in line.lower():
                projects.append(line.strip())

    return list(set(projects))