from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_match(resume_text, job_text):

    resume_embedding = model.encode([resume_text])

    job_embedding = model.encode([job_text])

    similarity = cosine_similarity(
        resume_embedding,
        job_embedding
    )[0][0]

    return round(similarity * 100, 2)


if __name__ == "__main__":

    resume = """
    Java
    Python
    React
    MySQL
    Git
    """

    job = """
    Java Developer

    Java
    React
    Docker
    Git
    """

    score = calculate_match(resume, job)

    print("\nAI Match Score:", score, "%")