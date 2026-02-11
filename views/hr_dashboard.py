import streamlit as st
import sqlite3
import pandas as pd
import os
from embeddings import get_embedding, load_index, save_index, create_index, search_candidates
from database import DB_NAME

def show_hr_dashboard():
    st.header("HR Dashboard")

    tab1, tab2 = st.tabs(["Add New Job", "View Candidates"])

    with tab1:
        st.subheader("Post a New Job")
        title = st.text_input("Job Title")
        description = st.text_area("Job Description", height=200)

        if st.button("Add Job"):
            if title and description:
                try:
                    conn = sqlite3.connect(DB_NAME)
                    c = conn.cursor()
                    c.execute("INSERT INTO jobs (title, description) VALUES (?, ?)", (title, description))
                    job_id = c.lastrowid
                    conn.commit()
                    conn.close()
                    
                    # Initialize empty FAISS index for this job
                    index = create_index()
                    save_index(job_id, index, [])
                    
                    st.success(f"Job '{title}' posted successfully! (ID: {job_id})")
                except Exception as e:
                    st.error(f"Error adding job: {e}")
            else:
                st.warning("Please fill in both title and description.")

    with tab2:
        st.subheader("Rank Candidates")
        
        # Fetch jobs
        conn = sqlite3.connect(DB_NAME)
        jobs_df = pd.read_sql_query("SELECT * FROM jobs", conn)
        conn.close()
        
        if not jobs_df.empty:
            job_titles = dict(zip(jobs_df['title'], jobs_df['id']))
            selected_job_title = st.selectbox("Select Job Role", list(job_titles.keys()))
            selected_job_id = job_titles[selected_job_title]
            
            # Fetch job description for context
            job_description = jobs_df[jobs_df['id'] == selected_job_id]['description'].iloc[0]
            with st.expander("View Job Description"):
                st.write(job_description)

            extra_keywords = st.text_input("Enter Additional Keywords (Optional) - e.g. 'Python, AWS, React'")

            if st.button("Rank Candidates"):
                # Construct query: Job Description + Extra Keywords
                query_text = job_description + " " + extra_keywords
                
                # Search FAISS
                results = search_candidates(selected_job_id, query_text)
                
                if results:
                    st.write(f"Found {len(results)} candidates (Top 10):")
                    
                    conn = sqlite3.connect(DB_NAME)
                    
                    for res in results:
                        try:
                            candidate_id = res.get('id')
                            similarity = res['similarity_score']
                            
                            if candidate_id:
                                # Fetch full details from DB
                                cand = pd.read_sql_query(f"SELECT * FROM candidates WHERE id = {candidate_id}", conn)
                                
                                if not cand.empty:
                                    c = cand.iloc[0]
                                    
                                    with st.expander(f"**{c['name']}** (ATS Score: {c['ats_score']:.1f}%)"):
                                        st.write(f"**Email:** {c['email']}")
                                        st.write(f"**Similarity Score:** {similarity:.4f}")
                                        st.write(f"**Keyword Score:** {c['keyword_score']:.1f}%")
                                        
                                        # Resume Download Button
                                        resume_path = os.path.join("resumes", c['resume_path'])
                                        if os.path.exists(resume_path):
                                            with open(resume_path, "rb") as f:
                                                pdf_data = f.read()
                                                st.download_button(
                                                    label="Download Resume",
                                                    data=pdf_data,
                                                    file_name=c['resume_path'],
                                                    mime="application/pdf"
                                                )
                                        else:
                                            st.warning("Resume file not found.")
                                else:
                                    st.warning(f"Candidate ID {candidate_id} found in index but not in database.")
                            else:
                                # Legacy record without ID
                                st.warning(f"Found legacy candidate record without ID in vector store. (Match Score: {similarity:.4f})")
                                
                        except Exception as e:
                            st.error(f"Error displaying result: {e}")
                            
                    conn.close()
                else:
                    st.info("No candidates found for this job yet.")
        else:
            st.info("No jobs posted yet.")
