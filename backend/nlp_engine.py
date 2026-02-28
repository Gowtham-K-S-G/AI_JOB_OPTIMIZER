from sentence_transformers import SentenceTransformer
import numpy as np

# Load model once (global)
model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_embedding(text: str):
    """
    Convert text into semantic vector embedding
    """
    embedding = model.encode(text)
    return embedding.tolist()


def calculate_similarity(embedding1, embedding2):
    """
    Calculate cosine similarity between two vectors
    """
    emb1 = np.array(embedding1)
    emb2 = np.array(embedding2)

    similarity = np.dot(emb1, emb2) / (
        np.linalg.norm(emb1) * np.linalg.norm(emb2)
    )

    return float(similarity)
