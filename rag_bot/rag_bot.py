from sentence_transformers import SentenceTransformer
import chromadb

class RAGBot:
    def __init__(self):
        self.client = chromadb.Client()
        try:
            self.collection = self.client.create_collection(name="docs")
        except:
            self.collection = self.client.get_collection(name="docs")

        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

    def add_document(self, text_chunks):
        embeddings = self.embedder.encode(text_chunks).tolist()
        ids = [f"id{i}" for i in range(len(text_chunks))]
        self.collection.add(documents=text_chunks, embeddings=embeddings, ids=ids)

    def query(self, question):
        query_embed = self.embedder.encode([question]).tolist()[0]
        results = self.collection.query(query_embeddings=[query_embed], n_results=5)
        # Return the most relevant chunks directly
        answer_parts = []
        for sublist in results['documents']:
            for doc in sublist:
                if doc.strip() not in answer_parts:
                    answer_parts.append(doc.strip())
        # Combine into a neat multi-line answer
        return "\n\n".join(answer_parts)
