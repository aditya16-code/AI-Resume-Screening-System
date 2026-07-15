from skills import extract_skills

def parse_job_description(job_text):
    skills = extract_skills(job_text)
    return skills


if __name__ == "__main__":

    job_description = """
    We are looking for a Software Developer.

    Required Skills:
    Java
    React
    Spring Boot
    MySQL
    Git
    Docker

    Good knowledge of Data Structures and Algorithms.
    """

    skills = parse_job_description(job_description)

    print("\n========== JOB SKILLS ==========\n")

    for skill in skills:
        print("✔", skill)