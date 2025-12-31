import faiss
import pickle
from llama_cpp import Llama
from sentence_transformers import SentenceTransformer
from safety import is_dangerous

MODEL_PATH = "models/llama-3.2-8b-instruct-q4_k_m.gguf"
INDEX_PATH = "vectorstore/faiss.index"
CHUNK_PATH = "vectorstore/chunks.pkl"

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,
    n_threads=8
)

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
index = faiss.read_index(INDEX_PATH)

with open(CHUNK_PATH, "rb") as f:
    CHUNKS = pickle.load(f)

with open("prompts/system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

def retrieve_context(query, k=3):
    q_emb = embedder.encode([query]).astype("float32")
    _, indices = index.search(q_emb, k)
    return [CHUNKS[i] for i in indices[0]]

def chat(question: str) -> str:
    if is_dangerous(question):
        return (
            "Tôi không thể hỗ trợ câu hỏi mang tính chẩn đoán hoặc điều trị.\n\n"
            "Vui lòng tham khảo ý kiến bác sĩ."
        )

    contexts = retrieve_context(question)
    context_text = "\n\n".join(contexts)

    prompt = f"""
{SYSTEM_PROMPT}

Context:
{context_text}

User question:
{question}

Answer:
"""

    output = llm(prompt, max_tokens=512)
    return output["choices"][0]["text"]
