from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
import pdfplumber
import json
from models import db, Analysis
from services.skill_analyzer import analyze_skill_gap
from services.roadmap_generator import generate_roadmap
from services.interview_generator import generate_interview_questions

resume_bp = Blueprint("resume", __name__)

@resume_bp.route("/upload-resume", methods=["POST"])
@jwt_required()
def upload_resume():
    try:
        user_id = get_jwt_identity()

        if "resume" not in request.files:
            return jsonify({"error": "No resume file uploaded."}), 400

        file = request.files["resume"]

        if file.filename == "":
            return jsonify({"error": "No file selected."}), 400

        if not file.filename.lower().endswith(".pdf"):
            return jsonify({"error": "Only PDF files are supported."}), 400

        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        if not text.strip():
            return jsonify({"error": "Could not extract text from PDF."}), 400

        resume_text = text.strip()
        job_description = request.form.get("job_description", "").strip()

        if not job_description:
            return jsonify({"resume_text": resume_text}), 200

        result = analyze_skill_gap(resume_text, job_description)
        roadmap = generate_roadmap(result["missing_skills"])
        result["roadmap"] = roadmap

        interview_questions = generate_interview_questions(
            job_description, result["missing_skills"]
        )
        result["interview_questions"] = interview_questions
        result["resume_text"] = resume_text

        new_analysis = Analysis(
            user_id=user_id,
            resume_text=resume_text,
            job_description=job_description,
            match_score=result["match_score"],
            matched_skills=json.dumps(result["matched_skills"]),
            missing_skills=json.dumps(result["missing_skills"]),
            roadmap=json.dumps(roadmap),
            interview_questions=json.dumps(interview_questions),
        )
        db.session.add(new_analysis)
        db.session.commit()

        result["id"] = new_analysis.id

        return jsonify(result), 200

    except Exception as e:
        return jsonify({
            "error": "An error occurred while processing the resume.",
            "details": str(e)
        }), 500