from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load tokenizer and model manually
tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")


def analyze_resume_and_job(resume_text, job_description):

    prompt = f"""
You are an AI recruiter.

Resume:
{resume_text}

Job Description:
{job_description}

Tell match quality, missing skills, and improvement suggestions.
"""

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

    outputs = model.generate(
        **inputs,
        max_length=200
    )

    result = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return result
