# AI Skill Gap Analyzer — Interview Q&A Prep

## 🔹 Project Overview

**Q: What does your project do?**
> A resume analysis tool where a user uploads their resume (PDF) and a job description. The system extracts text from the PDF, uses Google's Gemini AI to compare skills in the resume against the job requirements, calculates a match score, identifies missing skills, and generates a personalised week-by-week learning roadmap and likely interview questions. Results are saved to a database so users can view their analysis history.

**Q: What's your tech stack?**
> Backend: Flask (Python), SQLAlchemy + SQLite for the database, pdfplumber for PDF text extraction, Google Gemini API for AI-based skill analysis.
> Frontend: React (built with Vite), plain CSS for styling.

---

## 🔹 Backend & AI

**Q: How does the resume analysis work end-to-end?**
> 1. User uploads a PDF and pastes a job description on the frontend.
> 2. Frontend sends both to the `/upload-resume` Flask endpoint as form data.
> 3. Backend extracts text from the PDF using pdfplumber.
> 4. The extracted text and job description are sent to Gemini AI with a prompt asking it to extract skills, compare them, and return structured JSON.
> 5. The result is used to generate a learning roadmap and interview questions.
> 6. Everything is saved to the database and returned to the frontend.

**Q: Why did you use an LLM instead of simple keyword matching?**
> Keyword matching only works for exact word matches. An LLM understands context — for example, it can recognize that "built REST APIs" implies REST API skills even if "REST API" isn't listed as a separate skill.

---

## 🔹 Database

**Q: Why did you add a database?**
> To let users see their past analyses instead of losing the result after every session, and to demonstrate a real, persistent application.

**Q: Why SQLite?**
> Lightweight, file-based, no separate server setup needed — ideal for this scale. Using SQLAlchemy as an ORM means switching to PostgreSQL later needs minimal code changes.

---

## 🔹 Interview Question Generator Feature

**Q: What's the interview question generator feature?**
> After analyzing the resume and job description, the app uses Gemini AI again to generate likely interview questions for that specific role, tailored to the job description and the candidate's missing skills. Each question has a type (technical, weakness-probing, behavioral) and a short tip.

**Q: Why generate different types of questions?**
> Real interviews aren't just technical — interviewers probe weak areas and ask behavioral questions. This gives a more realistic, well-rounded prep experience.

**Q: How is it personalized?**
> The prompt passes the missing skills from the skill gap analysis, so the AI generates questions specifically targeting each user's actual weak areas.

---

*(More sections will be added: Authentication, Dashboard, Deployment, etc.)*