from pymilvus import connections, Collection
import numpy as np
from .pg import get_identity_name

connections.connect(host="milvus", port="19530")
collection = Collection("face_embeddings")
collection.load()

def search(emb):
    res = collection.search(
        data=[emb.tolist()],
        anns_field="embedding",
        param={"metric_type":"COSINE","params":{"ef":64}},
        limit=1
    )
    if not res[0] or len(res[0]) == 0:
        return None, 0
    hit = res[0][0]
    identity_id = hit.entity.get("identity_id")
    score = hit.score
    # Get the name from PostgreSQL
    name = get_identity_name(identity_id) if identity_id else None
    return name, score

def insert_vectors(identity_id, vectors):
    data = [
        [identity_id for _ in vectors],
        [v.tolist() for v in vectors]
    ]
    collection.insert(data)
    collection.flush()
