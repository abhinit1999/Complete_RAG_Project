from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch
import os
from pathlib import Path

# Example usage
if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    data_dir = base_dir / "data"
    faiss_dir = base_dir / "faiss_store"
    
    docs = load_all_documents(str(data_dir))
    store = FaissVectorStore(str(faiss_dir))
    faiss_path = os.path.join(faiss_dir, "faiss.index")
    meta_path = os.path.join(faiss_dir, "metadata.pkl")
    if os.path.exists(faiss_path) and os.path.exists(meta_path):
        store.load()
    else:
        store.build_from_documents(docs)
    #print(store.query("What is attention mechanism?", top_k=3))
    rag_search = RAGSearch()
    query = "What is attention mechanism?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)