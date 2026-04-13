import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Initialize the model globally
model = SentenceTransformer("all-MiniLM-L6-v2")

def chunk_text(text, chunk_size=200, overlap=50):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i : i + chunk_size])
        chunks.append(chunk)
    return chunks

def load_or_build_faiss(chunks: list) -> tuple:
    # 1. Generate embeddings using lowercase .encode
    embeddings = model.encode(chunks)
    embeddings = np.array(embeddings).astype('float32')

    # 2. Ensure embeddings is 2D (N samples, D dimensions)
    if embeddings.ndim == 1:
        embeddings = embeddings.reshape(1, -1)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index, chunks

def search_chunks(index, chunks, query, top_k=3) -> list:
    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype('float32')

    # Force query to 2D
    if query_embedding.ndim == 1:
        query_embedding = query_embedding.reshape(1, -1)

    distances, indices = index.search(query_embedding, top_k)
    return [chunks[i] for i in indices[0] if i != -1]
