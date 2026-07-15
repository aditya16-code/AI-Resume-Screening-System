from parser import extract_pdf_text
from ats_score import calculate_ats_score

resume = extract_pdf_text("ai/resumes/Rahul_Sharma_Resume.pdf")

result = calculate_ats_score(resume)

print("\n=========== ATS REPORT ===========\n")

print("Overall ATS Score :", result["overall"], "%")

print("Skills Score      :", result["skills"], "%")
print("Education Score   :", result["education"], "%")
print("Experience Score  :", result["experience"], "%")
print("Projects Score    :", result["projects"], "%")

print("\nMatched Skills")

for skill in result["candidate_skills"]:
    print("✔", skill)

print("\nMissing Skills")

missing = set(result["required_skills"]) - set(result["candidate_skills"])

if missing:
    for skill in sorted(missing):
        print("✖", skill)
else:
    print("None")