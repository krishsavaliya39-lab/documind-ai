from functools import lru_cache
from sentence_transformers import SentenceTransformer, util
from documents.models import DocumentChunk

@lru_cache
def get_model():
    return SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

def search(user, question, document=None, top_k=6):
    query = DocumentChunk.objects.filter(document__owner=user)
    if document:
        query = query.filter(document=document)
    chunks = list(query)
    if not chunks:
        return []
    model = get_model()
    for chunk in chunks:
        if chunk.embedding is None:
            chunk.embedding = model.encode(chunk.text).tolist()
            chunk.save()
    scores = util.cos_sim(model.encode(question), [c.embedding for c in chunks])[0].tolist()
    ranked = sorted(zip(scores, chunks), key=lambda x: x[0], reverse=True)
    return [chunk for score, chunk in ranked[:top_k]]
