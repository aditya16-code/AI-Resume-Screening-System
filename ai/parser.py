import re
import pdfplumber
from docx import Document
from skills import extract_skills


# ==========================================
# Extract text from PDF
# ==========================================
def extract_pdf_text(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# ==========================================
# Extract text from DOCX
# ==========================================
def extract_docx_text(file_path):
    doc = Document(file_path)

    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


# ==========================================
# Extract Email
# ==========================================
def extract_email(text):

    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# ==========================================
# Extract Phone Number
# ==========================================
def extract_phone(text):

    pattern = r"(\+91[- ]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not Found"


# ==========================================
# Extract Name
# ==========================================
def extract_name(text):

    lines = text.split("\n")

    blacklist = [
        "resume",
        "curriculum",
        "vitae",
        "software developer",
        "developer",
        "engineer",
        "summary",
        "profile",
        "objective",
        "education",
        "skills",
        "projects",
        "experience",
        "contact",
        "phone",
        "email",
        "address"
    ]

    for line in lines:

        line = line.strip()

        if line == "":
            continue

        lower = line.lower()

        if any(word in lower for word in blacklist):
            continue

        words = line.split()

        if 2 <= len(words) <= 4:

            valid = True

            for word in words:
                if not word.replace(".", "").isalpha():
                    valid = False
                    break

            if valid:
                return line

    return "Not Found"


# ==========================================
# Main Program
# ==========================================
if __name__ == "__main__":

    file = "ai/resumes/sample_resume.pdf"

    if file.endswith(".pdf"):
        resume = extract_pdf_text(file)

    elif file.endswith(".docx"):
        resume = extract_docx_text(file)

    else:
        print("Unsupported File Format")
        exit()

    print("\n=========== RESUME DETAILS ===========\n")

    print("Name  :", extract_name(resume))
    print("Email :", extract_email(resume))
    print("Phone :", extract_phone(resume))

    print("\nSkills Found:")

    skills = extract_skills(resume)

    if skills:
        for skill in skills:
            print("✔", skill)
    else:
        print("No skills detected.")

    print("\n======================================")