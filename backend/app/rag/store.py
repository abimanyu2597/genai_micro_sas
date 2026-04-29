from pathlib import Path
from typing import List, Dict, Any
import uuid, faiss
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
DATA_DIR = Path("data/uploads"); DATA_DIR.mkdir(parents=True, exist_ok=True)
class RagStore:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self.chunks: List[Dict[str, Any]] = []
    def chunk_text(self, text: str, size=700, overlap=120):
        text = " ".join(text.split()); out=[]; start=0
        while start < len(text):
            c=text[start:start+size]
            if c.strip(): out.append(c)
            start += size-overlap
        return out
    def read_file(self, path: Path):
        if path.suffix.lower()==".pdf":
            return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
        return path.read_text(encoding="utf-8", errors="ignore")
    def add_file(self, file_name: str, content: bytes):
        path = DATA_DIR / f"{uuid.uuid4().hex}_{file_name}"; path.write_bytes(content)
        chunks = self.chunk_text(self.read_file(path))
        if not chunks: return {"file": file_name, "chunks": 0}
        emb = self.model.encode(chunks, normalize_embeddings=True).astype("float32")
        if self.index is None: self.index = faiss.IndexFlatIP(emb.shape[1])
        self.index.add(emb)
        for c in chunks: self.chunks.append({"id":len(self.chunks),"file":file_name,"text":c})
        return {"file": file_name, "chunks": len(chunks)}
    def search(self, query: str, k=4):
        if self.index is None or not self.chunks: return []
        q = self.model.encode([query], normalize_embeddings=True).astype("float32")
        scores, ids = self.index.search(q, k); res=[]
        for score, idx in zip(scores[0], ids[0]):
            if idx == -1: continue
            item = self.chunks[int(idx)].copy(); item["score"] = float(score); res.append(item)
        return res
rag_store = RagStore()
