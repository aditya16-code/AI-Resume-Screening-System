from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

styles = getSampleStyleSheet()


def generate_pdf_report(candidate_name, result, recommendation):

    os.makedirs("ai/reports", exist_ok=True)

    filename = f"ai/reports/{candidate_name}_Report.pdf"

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("<b>AI Resume Screening Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Candidate:</b> {candidate_name}", styles["Heading2"]))

    story.append(Paragraph(f"<b>Overall ATS Score:</b> {result['overall']}%", styles["BodyText"]))
    story.append(Paragraph(f"<b>Recommendation:</b> {recommendation['recommendation']}", styles["BodyText"]))

    story.append(Paragraph("<b>Matched Skills</b>", styles["Heading2"]))

    for skill in result["matched_skills"]:
        story.append(Paragraph("✔ " + skill, styles["BodyText"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))

    if result["missing_skills"]:
        for skill in result["missing_skills"]:
            story.append(Paragraph("✖ " + skill, styles["BodyText"]))
    else:
        story.append(Paragraph("None", styles["BodyText"]))

    story.append(Paragraph("<b>Projects</b>", styles["Heading2"]))

    for project in result["projects_found"]:
        story.append(Paragraph(project, styles["BodyText"]))

    doc.build(story)

    print("Generated:", filename)