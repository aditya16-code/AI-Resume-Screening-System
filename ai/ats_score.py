from extractor import (
    extract_skills,
    extract_education,
    extract_experience,
    extract_projects
)

from job_reader import read_job_description


# ===========================================
# Calculate percentage match
# ===========================================
def percentage_match(candidate, required):

    if len(required) == 0:
        return 100.0

    matched = len(set(candidate) & set(required))

    return round((matched / len(required)) * 100, 2)


# ===========================================
# Calculate ATS Score
# ===========================================
def calculate_ats_score(resume_text, job_file):

    # Read Job Description
    job = read_job_description(job_file)

    # Extract Resume Information
    candidate_skills = extract_skills(resume_text)
    candidate_education = extract_education(resume_text)
    candidate_experience = extract_experience(resume_text)
    candidate_projects = extract_projects(resume_text)

    # ------------------------------------
    # Individual Scores
    # ------------------------------------

    skill_score = percentage_match(
        candidate_skills,
        job["skills"]
    )

    education_score = percentage_match(
        candidate_education,
        job["education"]
    )

    # Experience
    if len(candidate_experience) > 0:
        experience_score = 100
    else:
        experience_score = 0

    # Projects
    project_score = min(len(candidate_projects) * 25, 100)

    # ------------------------------------
    # Final Weighted Score
    # ------------------------------------

    overall_score = (

        skill_score * 0.60 +

        experience_score * 0.20 +

        education_score * 0.10 +

        project_score * 0.10

    )

    overall_score = round(overall_score, 2)

    # Missing Skills
    missing_skills = sorted(
        list(
            set(job["skills"]) -
            set(candidate_skills)
        )
    )

    # Matched Skills
    matched_skills = sorted(
        list(
            set(job["skills"]) &
            set(candidate_skills)
        )
    )

    return {

        "overall": overall_score,

        "skills": skill_score,

        "education": education_score,

        "experience": experience_score,

        "projects": project_score,

        "candidate_skills": candidate_skills,

        "required_skills": job["skills"],

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "education_found": candidate_education,

        "experience_found": candidate_experience,

        "projects_found": candidate_projects

    }


# ===========================================
# Test
# ===========================================

if __name__ == "__main__":

    from parser import extract_pdf_text

    resume = extract_pdf_text(
        "ai/resumes/Rahul_Sharma_Resume.pdf"
    )

    result = calculate_ats_score(
        resume,
        "ai/jobs/job_description.txt"
    )

    print("\n========== ATS REPORT ==========\n")

    print("Overall ATS Score :", result["overall"], "%")

    print("Skills Score      :", result["skills"], "%")
    print("Education Score   :", result["education"], "%")
    print("Experience Score  :", result["experience"], "%")
    print("Projects Score    :", result["projects"], "%")

    print("\nMatched Skills")
    for skill in result["matched_skills"]:
        print("✔", skill)

    print("\nMissing Skills")
    if result["missing_skills"]:
        for skill in result["missing_skills"]:
            print("✖", skill)
    else:
        print("None")

    print("\nProjects Found")
    for project in result["projects_found"]:
        print("•", project)

    print("\n================================")