import json
from database import SessionLocal
from models import Resume, Job
from nlp_engine import generate_embedding, calculate_similarity


def recommend_jobs(resume_id):

    db = SessionLocal()

    resume = db.query(Resume).filter(Resume.id == resume_id).first()

    resume_embedding = json.loads(resume.embedding)

    jobs = db.query(Job).all()

    recommendations = []

    for job in jobs:

        job_embedding = generate_embedding(job.description)

        similarity = calculate_similarity(
            resume_embedding,
            job_embedding
        )

        recommendations.append({
            "job_title": job.title,
            "company": job.company,
            "match_percentage": round(similarity * 100, 2)
        })

    db.close()

    recommendations.sort(
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    return recommendations
