def keyword_match_score(jd_text, resume_text):
    """Calculates the percentage of JD keywords present in the resume."""
    if not jd_text or not resume_text:
        return 0.0
        
    jd_keywords = set(jd_text.lower().split()) # Use set for unique keywords and O(1) lookups
    resume_words = set(resume_text.lower().split())
    
    if not jd_keywords:
        return 0.0

    matched = sum(1 for word in jd_keywords if word in resume_words)
    return (matched / len(jd_keywords)) * 100

def final_ats_score(similarity_score, keyword_score):
    """
    Computes the weighted final ATS score.
    similarity_score: -1.0 to 1.0 (float) - Cosine distance. We expect 0-1 for positive semantics.
    keyword_score: 0.0 to 100.0 (float)
    """
    # Normalize similarity_score to 0-100 scale.
    # Cosine can be negative, but for documents usually 0-1.
    # Let's clip at 0 just in case.
    sim_score = max(0, similarity_score)
    sim_score_100 = sim_score * 100
    
    final_score = (0.7 * sim_score_100) + (0.3 * keyword_score)
    return round(final_score, 2)
