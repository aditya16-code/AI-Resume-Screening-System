from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import sys

app = Flask(__name__)
CORS(app)

# -----------------------------
# Add AI folder to Python path
# -----------------------------
AI_PATH = os.path.join(os.path.dirname(__file__), "..", "ai")
sys.path.append(AI_PATH)

from parser import extract_pdf_text
from ats_score import calculate_ats_score

RESUME_FOLDER = os.path.join(AI_PATH, "resumes")
JOB_FILE = os.path.join(AI_PATH, "jobs", "job_description.txt")


@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "AI Resume Screening API Running!"
    })


# -----------------------------
# Upload Resume
# -----------------------------
@app.route("/upload", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return jsonify({"error": "No resume uploaded"}), 400

    file = request.files["resume"]

    os.makedirs(RESUME_FOLDER, exist_ok=True)

    file.save(os.path.join(RESUME_FOLDER, file.filename))

    return jsonify({
        "status": "success",
        "message": "Resume Uploaded Successfully"
    })


# -----------------------------
# Upload Job Description
# -----------------------------
@app.route("/upload-job", methods=["POST"])
def upload_job():

    if "job" not in request.files:
        return jsonify({"error": "No Job Description Uploaded"}), 400

    file = request.files["job"]

    os.makedirs(os.path.join(AI_PATH, "jobs"), exist_ok=True)

    save_path = os.path.join(AI_PATH, "jobs", "job_description.txt")

    file.save(save_path)

    return jsonify({
        "status": "success",
        "message": "Job Description Uploaded Successfully"
    })


# -----------------------------
# Rank Candidates
# -----------------------------
@app.route("/rank")
def rank():

    candidates = []

    if not os.path.exists(JOB_FILE):
        return jsonify({"error": "Upload Job Description First"}), 400

    for file in os.listdir(RESUME_FOLDER):

        if file.endswith(".pdf"):

            resume_path = os.path.join(RESUME_FOLDER, file)

            resume_text = extract_pdf_text(resume_path)

            score = calculate_ats_score(
                resume_text,
                JOB_FILE
            )

            candidates.append({

                "candidate": file.replace(".pdf", ""),

                "score": score["overall"],

                "matched_skills": score["matched_skills"],

                "missing_skills": score["missing_skills"]

            })

    candidates.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return jsonify(candidates)


if __name__ == "__main__":
    app.run(debug=True)