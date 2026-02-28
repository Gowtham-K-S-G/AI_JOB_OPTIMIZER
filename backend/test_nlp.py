from nlp_engine import generate_embedding, calculate_similarity

resume = "Python developer with experience in machine learning"
job = "Looking for machine learning engineer with Python skills"

emb1 = generate_embedding(resume)
emb2 = generate_embedding(job)

score = calculate_similarity(emb1, emb2)

print("Similarity Score:", score)
