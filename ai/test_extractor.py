from parser import extract_pdf_text
from extractor import *

resume = extract_pdf_text("ai/resumes/Rahul_Sharma_Resume.pdf")

print("========== SKILLS ==========")
print(extract_skills(resume))

print("\n========== EDUCATION ==========")
print(extract_education(resume))

print("\n========== EXPERIENCE ==========")
print(extract_experience(resume))

print("\n========== PROJECTS ==========")
print(extract_projects(resume))