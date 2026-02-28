from llm_engine import analyze_resume_and_job

resume = "Python developer with machine learning experience"
job = "Looking for deep learning engineer with Python and NLP skills"

response = analyze_resume_and_job(resume, job)

print("\nAI Analysis:\n")
print(response)
