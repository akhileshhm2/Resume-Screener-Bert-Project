# import re
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# def normalize_text(s: str) -> str:
#     if not s:
#         return ""
#     s = s.lower()
#     s = re.sub(r'[^a-z0-9\s]', ' ', s)
#     s = re.sub(r'\s+', ' ', s).strip()
#     return s

# def score_resume_against_jd(resume_text, jd_text):
#     r = normalize_text(resume_text)
#     j = normalize_text(jd_text)

#     if not r or not j:
#         return 0.0

#     # TF-IDF similarity
#     vect = TfidfVectorizer(stop_words='english').fit_transform([r, j])
#     sim = cosine_similarity(vect[0:1], vect[1:2])[0][0]

#     # Convert similarity (0–1) to more realistic ATS score ranges
#     # Old: sim * 100  (too low for real resumes)
#     # New formula boosts values into realistic ATS percentages:
#     score = (sim ** 0.5) * 85 + 15  

#     return round(score, 2)


# utils/scoring.py

from sentence_transformers import SentenceTransformer, util

# Load a good lightweight model once (global)
model = SentenceTransformer("all-MiniLM-L6-v2")

def score_resume_against_jd(resume_text: str, job_description: str) -> float:
    """
    Calculate resume-JD similarity using BERT sentence embeddings.
    Returns a score between 0–100.
    """

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    jd_embedding = model.encode(job_description, convert_to_tensor=True)

    # Cosine similarity
    similarity = util.cos_sim(resume_embedding, jd_embedding).item()

    # Convert -1..1 to 0..100 for UI
    score = round(((similarity + 1) / 2) * 100, 2)

    return score
# utils/shortlist.py
from resume_app.models import AnalysisResult


from django.db.models import Max

import re

def normalize_name(name):
    name = name or "unknown"
    name = name.lower()
    name = re.sub(r'\s+', ' ', name)
    return name.strip()


def shortlist_top_candidates(limit=5, min_score=None):
    """
    Deduplicates by:
    - normalized candidate name
    - score rounded to 2 decimals (same as UI)
    """

    queryset = (
        AnalysisResult.objects
        .select_related('uploaded_resume')
        .order_by('-score', 'id')
    )

    if min_score is not None:
        queryset = queryset.filter(score__gte=min_score)

    seen_keys = set()
    shortlisted = []

    for result in queryset:
        name_key = normalize_name(result.candidate_name)
        score_key = float(f"{result.score:.2f}")  # 🔑 CRITICAL FIX

        dedup_key = (name_key, score_key)

        if dedup_key in seen_keys:
            continue

        seen_keys.add(dedup_key)
        shortlisted.append(result)

        if len(shortlisted) >= limit:
            break

    return shortlisted

