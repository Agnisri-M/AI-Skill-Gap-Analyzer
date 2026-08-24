import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_interview_questions(job_description, missing_skills):
    missing_skills_text = ", ".join(missing_skills) if missing_skills else "none"

    prompt = f"""
You are an experienced technical interviewer.

Based on the JOB DESCRIPTION below, generate likely interview questions
a candidate applying for this role would be asked.

Include:
- 3 technical questions based on the core skills required in the job description
- 2 questions that specifically probe the candidate's knowledge in these
  areas the candidate is currently weak in: {missing_skills_text}
- 1 general/behavioral question relevant to this type of role

For each question, include a short "tip" (1 sentence) on how to approach answering it.

Return ONLY valid JSON in this exact format, with no extra text, no markdown, no backticks:

{{
  "questions": [
    {{
      "question": "question text here",
      "type": "technical",
      "tip": "short tip here"
    }}
  ]
}}

JOB DESCRIPTION:
{job_description}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    if raw_text.startswith("```"):
        raw_text = raw_text.strip("`")
        if raw_text.startswith("json"):
            raw_text = raw_text[4:]
        raw_text = raw_text.strip()

    result = json.loads(raw_text)
    return result["questions"]