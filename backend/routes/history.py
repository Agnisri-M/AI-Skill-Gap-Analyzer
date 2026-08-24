import json
from flask import Blueprint, jsonify, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Analysis
from services.pdf_generator import generate_report_pdf

history_bp = Blueprint("history", __name__)


@history_bp.route("/history", methods=["GET"])
@jwt_required()
def get_history():
    try:
        user_id = get_jwt_identity()
        analyses = Analysis.query.filter_by(user_id=user_id).order_by(Analysis.created_at.desc()).all()
        return jsonify([a.to_dict() for a in analyses]), 200
    except Exception as e:
        return jsonify({"error": "Could not fetch history.", "details": str(e)}), 500


@history_bp.route("/history/<int:analysis_id>", methods=["GET"])
@jwt_required()
def get_single_analysis(analysis_id):
    try:
        user_id = get_jwt_identity()
        analysis = Analysis.query.filter_by(id=analysis_id, user_id=user_id).first()
        if not analysis:
            return jsonify({"error": "Analysis not found."}), 404
        return jsonify(analysis.to_dict()), 200
    except Exception as e:
        return jsonify({"error": "Could not fetch analysis.", "details": str(e)}), 500


@history_bp.route("/history/<int:analysis_id>", methods=["DELETE"])
@jwt_required()
def delete_analysis(analysis_id):
    try:
        user_id = get_jwt_identity()

        analysis = Analysis.query.filter_by(id=analysis_id, user_id=user_id).first()

        if not analysis:
            return jsonify({"error": "Analysis not found or not authorized."}), 404

        db.session.delete(analysis)
        db.session.commit()

        return jsonify({"message": "Analysis deleted successfully."}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Failed to delete analysis.", "details": str(e)}), 500


@history_bp.route("/history/<int:analysis_id>/download", methods=["GET"])
@jwt_required()
def download_report(analysis_id):
    try:
        user_id = get_jwt_identity()

        analysis = Analysis.query.filter_by(id=analysis_id, user_id=user_id).first()

        if not analysis:
            return jsonify({"error": "Analysis not found or not authorized."}), 404

        pdf_buffer = generate_report_pdf(analysis)

        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name=f"skill_gap_report_{analysis_id}.pdf",
            mimetype="application/pdf",
        )

    except Exception as e:
        return jsonify({"error": "Failed to generate report.", "details": str(e)}), 500


@history_bp.route("/stats", methods=["GET"])
@jwt_required()
def get_stats():
    try:
        user_id = get_jwt_identity()
        analyses = Analysis.query.filter_by(user_id=user_id).order_by(Analysis.created_at.asc()).all()

        if not analyses:
            return jsonify({
                "total_analyses": 0,
                "average_score": 0,
                "score_trend": [],
                "top_missing_skills": []
            }), 200

        total = len(analyses)
        avg_score = round(sum(a.match_score for a in analyses) / total)

        score_trend = [
            {
                "date": a.created_at.strftime("%b %d"),
                "score": a.match_score
            }
            for a in analyses
        ]

        skill_counts = {}
        for a in analyses:
            missing = json.loads(a.missing_skills) if a.missing_skills else []
            for skill in missing:
                skill_counts[skill] = skill_counts.get(skill, 0) + 1

        top_missing_skills = sorted(
            [{"skill": k, "count": v} for k, v in skill_counts.items()],
            key=lambda x: x["count"],
            reverse=True
        )[:5]

        return jsonify({
            "total_analyses": total,
            "average_score": avg_score,
            "score_trend": score_trend,
            "top_missing_skills": top_missing_skills
        }), 200

    except Exception as e:
        return jsonify({"error": "Could not fetch stats.", "details": str(e)}), 500