from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import io

def generate_report_pdf(analysis):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle", parent=styles["Heading1"], fontSize=18, spaceAfter=20
    )
    heading_style = ParagraphStyle(
        "HeadingStyle", parent=styles["Heading2"], fontSize=13, spaceAfter=8, textColor=colors.HexColor("#333")
    )
    body_style = styles["BodyText"]

    elements = []
    data = analysis.to_dict()

    elements.append(Paragraph("Skill Gap Analysis Report", title_style))
    elements.append(Spacer(1, 0.15 * inch))

    elements.append(Paragraph(f"Match Score: {data['match_score']}%", heading_style))
    elements.append(Spacer(1, 0.15 * inch))

    elements.append(Paragraph("Matched Skills:", heading_style))
    for skill in data["matched_skills"]:
        elements.append(Paragraph(f"• {skill}", body_style))
    elements.append(Spacer(1, 0.15 * inch))

    elements.append(Paragraph("Missing Skills:", heading_style))
    for skill in data["missing_skills"]:
        elements.append(Paragraph(f"• {skill}", body_style))
    elements.append(Spacer(1, 0.15 * inch))

    elements.append(Paragraph("Roadmap:", heading_style))
    for step in data["roadmap"]:
        elements.append(Paragraph(f"• {step}", body_style))
    elements.append(Spacer(1, 0.15 * inch))

    elements.append(Paragraph("Interview Questions:", heading_style))
    for q in data["interview_questions"]:
        elements.append(Paragraph(f"• {q}", body_style))

    doc.build(elements)
    buffer.seek(0)
    return buffer