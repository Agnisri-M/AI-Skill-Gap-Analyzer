from flask import Blueprint, request, jsonify
from services.skill_analyzer import analyze_skill_gap
from services.roadmap_generator import generate_roadmap


analyze_bp = Blueprint("analyze", __name__)


@analyze_bp.route("/analyze", methods=["POST"])
def analyze():
    try:
        # Get JSON data from the request
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Request body must contain JSON data."
            }), 400

        # Get resume and job description
        resume = data.get("resume", "").strip()
        job_description = data.get("job_description", "").strip()

        # Validate input
        if not resume:
            return jsonify({
                "error": "Resume text is required."
            }), 400

        if not job_description:
            return jsonify({
                "error": "Job description is required."
            }), 400

        # Analyze skill gap
        result = analyze_skill_gap(
            resume,
            job_description
        )

        # Generate personalised learning roadmap
        roadmap = generate_roadmap(
            result["missing_skills"]
        )

        # Add roadmap to analysis result
        result["roadmap"] = roadmap

        # Return final analysis
        return jsonify(result), 200

    except Exception as e:
        return jsonify({
            "error": "An error occurred while analyzing the resume.",
            "details": str(e)
        }), 500