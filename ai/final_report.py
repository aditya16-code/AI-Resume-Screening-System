from parser import extract_pdf_text
from ats_score import calculate_ats_score
from recommendation import generate_recommendation

resume = extract_pdf_text(
    "ai/resumes/Rahul_Sharma_Resume.pdf"
)

result = calculate_ats_score(resume)

report = generate_recommendation(result)

print("\n========== AI ATS REPORT ==========\n")

print("Overall ATS Score :", result["overall"], "%")
print("Recommendation    :", report["recommendation"])

print("\nMatched Skills")

for skill in result["candidate_skills"]:
    print("✔", skill)

print("\nStrengths")

for s in report["strengths"]:
    print("⭐", s)

print("\nMissing Skills")

if report["missing"]:
    for m in report["missing"]:
        print("✖", m)
else:
    print("None")

print("\n===================================")