import os
import faiss
import pdfplumber
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

PDF_DIR = "data/medical_docs"
INDEX_PATH = "vectorstore/faiss.index"
CHUNK_PATH = "vectorstore/chunks.pkl"

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def chunk_text(text, chunk_size=500, overlap=100):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size - overlap):
        chunks.append(" ".join(words[i:i + chunk_size]))
    return chunks

all_chunks = []

print("📄 Đang ingest nhiều file PDF...")

for filename in os.listdir(PDF_DIR):
    if not filename.lower().endswith(".pdf"):
        continue

    pdf_path = os.path.join(PDF_DIR, filename)
    print(f"➡️ Đọc: {filename}")

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            text = page.extract_text()
            if not text:
                continue

            page_chunks = chunk_text(text)
            for chunk in page_chunks:
                all_chunks.append(
                    f"[Nguồn: {filename} | Trang {page_num + 1}]\n{chunk}"
                )

print(f"🔹 Tổng số chunks: {len(all_chunks)}")

# Embedding
embeddings = embedder.encode(all_chunks, show_progress_bar=True)
embeddings = np.array(embeddings).astype("float32")

# FAISS
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, INDEX_PATH)

with open(CHUNK_PATH, "wb") as f:
    pickle.dump(all_chunks, f)

print("✅ Hoàn tất ingest tất cả PDF → FAISS")
