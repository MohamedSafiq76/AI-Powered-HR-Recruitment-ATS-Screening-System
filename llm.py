def generate_resume_feedback(resume_text, job_description):
    """
    Generates feedback for the candidate based on their resume and the JD.
    Currently uses a mock/rule-based approach. 
    Can be replaced with OpenAI/Gemini call.
    """
    feedback = []
    
    # 1. Check for basic keywords
    jd_keywords = set(job_description.lower().split())
    resume_words = set(resume_text.lower().split())
    
    missing_keywords = list(jd_keywords - resume_words)
    
    # Filter common stop words (very basic list)
    stop_words = {"a", "an", "the", "and", "or", "but", "is", "are", "was", "were", "in", "on", "at", "to", "for", "with", "by", "of"}
    important_missing = [w for w in missing_keywords if w not in stop_words and len(w) > 3]
    
    if important_missing:
        # Show top 5 missing keywords
        feedback.append(f"**Missing Keywords:** Consider adding these skills/terms if you have them: {', '.join(important_missing[:5])}")
    
    # 2. Length Check
    if len(resume_text.split()) < 100:
        feedback.append("**Resume Length:** Your resume seems a bit short. Elaborate more on your experience.")
        
    feedback.append("Overall, ensure your experience bullet points start with strong action verbs.")
    
    return "\n\n".join(feedback)
