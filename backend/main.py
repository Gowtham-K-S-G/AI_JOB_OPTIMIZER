from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json

# Database
from database import engine, SessionLocal
from models import Base, Resume, SavedJob

# AI engines
from nlp_engine import generate_embedding, calculate_similarity
from llm_engine import analyze_resume_and_job
from recommender import recommend_jobs

# PDF parser
from pdf_parser import extract_text_from_pdf


# Initialize FastAPI
app = FastAPI()


# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create database tables
Base.metadata.create_all(bind=engine)


# ===============================
# Request Models
# ===============================

class MatchRequest(BaseModel):
    resume_text: str
    job_description: str


# ===============================
# Root Endpoint
# ===============================

@app.get("/")
def home():
    return {"message": "AI Job Optimizer Backend Running"}


# ===============================
# Match Resume and Job
# ===============================

@app.post("/match")
def match_resume_job(request: MatchRequest):

    resume_embedding = generate_embedding(request.resume_text)
    job_embedding = generate_embedding(request.job_description)

    similarity = calculate_similarity(
        resume_embedding,
        job_embedding
    )

    ai_analysis = analyze_resume_and_job(
        request.resume_text,
        request.job_description
    )

    return {
        "similarity_score": similarity,
        "match_percentage": round(similarity * 100, 2),
        "ai_analysis": ai_analysis
    }


# ===============================
# Upload Resume
# ===============================

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    text = extract_text_from_pdf(file.file)

    embedding = json.dumps(generate_embedding(text))

    db = SessionLocal()

    resume = Resume(
        user_id=1,
        content=text,
        embedding=embedding
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)
    db.close()

    return {
        "message": "Resume uploaded and stored successfully",
        "resume_id": resume.id,
        "preview": text[:300]
    }


# ===============================
# Job Recommendations
# ===============================

@app.get("/recommend/{resume_id}")
def get_recommendations(resume_id: int):

    recommendations = recommend_jobs(resume_id)

    return {
        "resume_id": resume_id,
        "recommendations": recommendations
    }


# ===============================
# Save Job
# ===============================

@app.post("/save-job")
def save_job(job: dict):

    db = SessionLocal()

    saved = SavedJob(
        user_id=1,
        job_title=job["job_title"],
        company=job["company"],
        match_percentage=job["match_percentage"]
    )

    db.add(saved)
    db.commit()
    db.close()

    return {"message": "Job saved successfully"}


# ===============================
# Get Saved Jobs
# ===============================

@app.get("/saved-jobs")
def get_saved_jobs():

    db = SessionLocal()

    jobs = db.query(SavedJob).all()

    result = []

    for job in jobs:
        result.append({
            "job_title": job.job_title,
            "company": job.company,
            "match_percentage": job.match_percentage
        })

    db.close()

    return result
