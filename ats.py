import re

def preprocess_text(text):
    """
    Cleans text by lowering case and removing non-alphanumeric characters.
    Returns a set of unique words.
    """
    if not text:
        return set()
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return set(text.split())

def keyword_match_score(job_description, resume_text):
    """
    Calculates the percentage of JD keywords present in the resume.
    Uses regex-based preprocessing for better accuracy.
    """
    jd_keywords = preprocess_text(job_description)
    resume_words = preprocess_text(resume_text)
    
    if not jd_keywords:
        return 0.0
    
    match_count = len(jd_keywords.intersection(resume_words))
    score = (match_count / len(jd_keywords)) * 100
    return score

def final_ats_score(similarity_score, keyword_score):
    """
    Computes weighted ATS score: 
    70% Semantic Similarity + 30% Keyword Match
    """
    # Ensure similarity is between 0 and 1
    sim_score = max(0.0, min(float(similarity_score), 1.0))
    
    final_score = (sim_score * 0.7 * 100) + (keyword_score * 0.3)
    return round(final_score, 2)
