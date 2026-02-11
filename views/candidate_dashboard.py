import streamlit as st
import sqlite3
import os
import pandas as pd
import faiss
from utils import extract_text_from_pdf
from embeddings import add_resume_to_index
from ats import keyword_match_score, final_ats_score
from database import DB_NAME

def show_candidate_dashboard():
    st.header("Candidate Dashboard")

    conn = sqlite3.connect(DB_NAME)
    jobs_df = pd.read_sql_query("SELECT * FROM jobs", conn)
    conn.close()

    if not jobs_df.empty:
        job_titles = dict(zip(jobs_df['title'], jobs_df['id']))
        selected_job_title = st.selectbox("Select Job to Apply For", list(job_titles.keys()))
        selected_job_id = job_titles[selected_job_title]
        
        job_description = jobs_df[jobs_df['id'] == selected_job_id]['description'].iloc[0]
        st.info(f"**Job Description:**\n{job_description}")

        with st.form("application_form"):
            name = st.text_input("Full Name")
            email = st.text_input("Email Address")
            uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
            submitted = st.form_submit_button("Submit Application")

        if submitted:
            if name and email and uploaded_file:
                # Save file
                save_path = os.path.join("resumes", uploaded_file.name)
                with open(save_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Extract Text
                resume_text = extract_text_from_pdf(save_path)
                
                if resume_text:
                    # 1. Insert into DB to get candidate_id
                    # We utilize placeholders for scores initially
                    conn = sqlite3.connect(DB_NAME)
                    c = conn.cursor()
                    c.execute("""
                        INSERT INTO candidates 
                        (job_id, name, email, resume_path, ats_score, similarity_score, keyword_score) 
                        VALUES (?, ?, ?, ?, 0, 0, 0)
                    """, (selected_job_id, name, email, uploaded_file.name))
                    candidate_id = c.lastrowid
                    conn.commit()
                    
                    # 2. Add to FAISS with candidate_id
                    embedding = add_resume_to_index(selected_job_id, resume_text, candidate_id)
                    
                    # 3. Calculate Scores
                    from embeddings import get_embedding
                    import numpy as np
                    
                    # Normalize JD embedding for Cosine Similarity
                    jd_embedding = get_embedding(job_description)
                    faiss.normalize_L2(np.array([jd_embedding]))
                    
                    # Normalize Resume embedding (it was already normalized in add_resume_to_index but let's be safe if we reuse)
                    # Actually add_resume_to_index returns the raw embedding before normalization in my previous code? 
                    # Let's check embeddings.py... 
                    # Wait, in embeddings.py I normalize *inside* add_resume_to_index but return the *original*?
                    # Let's re-read embeddings.py modification...
                    # "embedding = get_embedding(resume_text) ... faiss.normalize_L2 ... return embedding"
                    # If I return the ORIGINAL, I need to normalize here for calculation.
                    
                    # Let's just use the function standard:
                    resume_embedding_norm = np.array([embedding])
                    faiss.normalize_L2(resume_embedding_norm)
                    
                    # Cosine similarity is dot product of normalized vectors
                    similarity = np.dot(resume_embedding_norm[0], jd_embedding)
                    
                    # Keyword Score
                    kw_score = keyword_match_score(job_description, resume_text)
                    
                    # Final ATS Score
                    ats_final = final_ats_score(float(similarity), kw_score)
                    
                    # 4. Update DB with Scores
                    c.execute("""
                        UPDATE candidates 
                        SET ats_score = ?, similarity_score = ?, keyword_score = ?
                        WHERE id = ?
                    """, (ats_final, float(similarity), kw_score, candidate_id))
                    conn.commit()
                    conn.close()
                    
                    st.success("Application Submitted Successfully!")
                    st.balloons()
                    
                    st.markdown(f"### Your ATS Analysis")
                    st.metric(label="ATS Score", value=f"{ats_final}%")
                    col1, col2 = st.columns(2)
                    col1.metric("Keyword Match", f"{kw_score:.1f}%")
                    col2.metric("Semantic Match", f"{float(similarity)*100:.1f}%")
                    
                    st.divider()
                    st.subheader("AI Feedback")
                    from llm import generate_resume_feedback
                    feedback = generate_resume_feedback(resume_text, job_description)
                    st.info(feedback)
                    
                else:
                    st.error("Could not extract text from the resume. Please ensure it's a valid text-based PDF.")
            else:
                st.warning("Please fill in all fields.")
    else:
        st.info("No jobs available at the moment.")
