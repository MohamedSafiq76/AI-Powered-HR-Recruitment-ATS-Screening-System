from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os
import pickle

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")
VECTOR_STORE_PATH = "vector_store"

def get_embedding(text):
    """Generates embedding for a given text."""
    return model.encode([text])[0]

def get_index_path(job_id):
    return os.path.join(VECTOR_STORE_PATH, f"job_{job_id}.index")

def get_meta_path(job_id):
    return os.path.join(VECTOR_STORE_PATH, f"job_{job_id}.pkl")

def create_index(dimension=384):
    """Creates a new FAISS index (Inner Product for Cosine Similarity)."""
    return faiss.IndexFlatIP(dimension)

def save_index(job_id, index, metadata):
    """Saves FAISS index and metadata for a specific job."""
    faiss.write_index(index, get_index_path(job_id))
    with open(get_meta_path(job_id), "wb") as f:
        pickle.dump(metadata, f)

def load_index(job_id):
    """Loads FAISS index and metadata for a specific job."""
    index_path = get_index_path(job_id)
    meta_path = get_meta_path(job_id)
    
    if os.path.exists(index_path) and os.path.exists(meta_path):
        index = faiss.read_index(index_path)
        with open(meta_path, "rb") as f:
            metadata = pickle.load(f)
        return index, metadata
    return create_index(), []

def add_resume_to_index(job_id, resume_text, candidate_id):
    """Adds a resume to the FAISS index for a specific job."""
    embedding = get_embedding(resume_text)
    
    # Normalize for Cosine Similarity
    faiss.normalize_L2(np.array([embedding]))
    
    index, metadata = load_index(job_id)
    
    # Add to FAISS
    index.add(np.array([embedding]))
    metadata.append({"id": candidate_id, "text": resume_text}) 
    
    save_index(job_id, index, metadata)
    return embedding

def search_candidates(job_id, query_text, k=10):
    """Searches for candidates matching the query in a specific job's index."""
    index, metadata = load_index(job_id)
    if index.ntotal == 0:
        return []
    
    query_embedding = get_embedding(query_text)
    
    # Normalize query for Cosine Similarity
    faiss.normalize_L2(np.array([query_embedding]))
    
    D, I = index.search(np.array([query_embedding]), k=k)
    
    results = []
    for distance, idx in zip(D[0], I[0]):
        if idx < len(metadata) and idx != -1:
            result = metadata[idx]
            # distance in IndexFlatIP IS the cosine similarity (if normalized)
            result['similarity_score'] = float(distance)
            results.append(result)
            
    return results
