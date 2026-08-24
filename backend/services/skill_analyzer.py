import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_skill_gap(resume_text, job_description):
    prompt = f"""
You are a skill-matching assistant for a job application tool.

Given a RESUME and a JOB DESCRIPTION, do the following:
1. Extract the technical skills mentioned or clearly implied in the resume.
2. Extract the technical skills required in the job description.
3. Compare them and find which required skills are matched and which are missing.
4. Calculate a match_score as a percentage (matched skills / total required skills * 100, rounded to nearest integer).

Return ONLY valid JSON in this exact format, with no extra text, no markdown, no backticks:

{{
  "resume_skills": ["skill1", "skill2"],
  "required_skills": ["skill1", "skill2"],
  "matched_skills": ["skill1"],
  "missing_skills": ["skill2"],
  "match_score": 75
}}

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    # Clean up in case Gemini wraps it in markdown code fences
    if raw_text.startswith("```"):
        raw_text = raw_text.strip("`")
        if raw_text.startswith("json"):
            raw_text = raw_text[4:]
        raw_text = raw_text.strip()

    result = json.loads(raw_text)
    return result