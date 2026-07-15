from extractor import (
    extract_skills,
    extract_education,
    extract_experience
)


def read_job_description(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return {

        "text": text,

        "skills": extract_skills(text),

        "education": extract_education(text),

        "experience": extract_experience(text)

    }


if __name__ == "__main__":

    job = read_job_description("ai/jobs/job_description.txt")

    print("\n========== JOB DETAILS ==========\n")

    print("Required Skills")

    for skill in job["skills"]:
        print("✔", skill)

    print("\nEducation")

    print(job["education"])

    print("\nExperience")

    print(job["experience"])