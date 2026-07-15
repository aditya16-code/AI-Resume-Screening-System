import os

from parser import extract_pdf_text
from ats_score import calculate_ats_score
from recommendation import generate_recommendation
from report_generator import generate_pdf_report

# ---------------------------------------
# Configuration
# ---------------------------------------

RESUME_FOLDER = "ai/resumes"
JOB_FILE = "ai/jobs/job_description.txt"

results = []

# ---------------------------------------
# Read All Resumes
# ---------------------------------------

for file in os.listdir(RESUME_FOLDER):

    if file.endswith(".pdf"):

        path = os.path.join(RESUME_FOLDER, file)

        resume_text = extract_pdf_text(path)

        # Calculate ATS Score
        score = calculate_ats_score(
            resume_text,
            JOB_FILE
        )

        # Generate Recommendation
        recommendation = generate_recommendation(score)

        # Candidate Name
        candidate_name = file.replace(".pdf", "")

        # Generate PDF Report
        generate_pdf_report(
            candidate_name,
            score,
            recommendation
        )

        results.append(
            (
                candidate_name,
                score,
                recommendation
            )
        )

# ---------------------------------------
# Sort by Overall Score
# ---------------------------------------

results.sort(
    key=lambda x: x[1]["overall"],
    reverse=True
)

# ---------------------------------------
# Display Ranking
# ---------------------------------------

print("\n")
print("=" * 60)
print("           AI RESUME SCREENING RESULTS")
print("=" * 60)

for rank, (candidate, score, recommendation) in enumerate(results, start=1):

    if rank == 1:
        medal = "🥇"

    elif rank == 2:
        medal = "🥈"

    elif rank == 3:
        medal = "🥉"

    else:
        medal = " "

    print(f"\n{medal} Rank #{rank}")
    print("-" * 60)

    print("Candidate      :", candidate)
    print("ATS Score      :", score["overall"], "%")
    print("Recommendation :", recommendation["recommendation"])

    print("\nMatched Skills")

    if score["matched_skills"]:
        for skill in score["matched_skills"]:
            print("   ✔", skill)
    else:
        print("   None")

    print("\nMissing Skills")

    if score["missing_skills"]:
        for skill in score["missing_skills"]:
            print("   ✖", skill)
    else:
        print("   None")

    print("\nEducation")

    if score["education_found"]:
        for edu in score["education_found"]:
            print("   •", edu)
    else:
        print("   None")

    print("\nExperience")

    if score["experience_found"]:
        for exp in score["experience_found"]:
            print(f"   • {exp[0]} {exp[1]}")
    else:
        print("   None")

    print("\nProjects")

    if score["projects_found"]:
        for project in score["projects_found"]:
            print("   •", project)
    else:
        print("   None")

    print("-" * 60)

print("\n")
print("=" * 60)
print("Reports Generated Successfully!")
print("Location: ai/reports/")
print("=" * 60)