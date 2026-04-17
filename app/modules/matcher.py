from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def compute_score(resume, jd):
    r = model.encode(resume)
    j = model.encode(jd)
    similarity = cosine_similarity([r], [j])[0][0]

    resume_words = set(resume.lower().split())
    jd_words = set(jd.lower().split())

    coverage = len(resume_words & jd_words) / (len(jd_words)+1)

    final_score = (0.6 * similarity) + (0.4 * coverage)

    return round(final_score*100,2), similarity, coverage
