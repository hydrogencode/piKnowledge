title: Search documents by meaning
keywords: anlamsal arama, semantic search, embeddings, belge arama, rag
1. Split documents into chunks, compute embeddings with a small local model or an API, store them (numpy or SQLite).
2. Search by cosine similarity; show the best chunks with their source.
3. Keep the index updated when files change.
Pitfalls: huge chunks; mixing languages without a multilingual model.
