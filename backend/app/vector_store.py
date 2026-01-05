# vector_store.py
import psycopg2, numpy as np

def search(emb):
    conn = psycopg2.connect("dbname=faceidx user=postgres password=postgres host=db")
    cur = conn.cursor()
    cur.execute("""
      SELECT i.full_name, 1 - (e.embedding <=> %s) AS score
      FROM face_embeddings e JOIN identities i ON i.id=e.identity_id
      ORDER BY e.embedding <=> %s LIMIT 1;
    """, (emb.tolist(), emb.tolist()))
    return cur.fetchone()

from pymilvus import connections, Collection
import numpy as np

connections.connect("default", host="milvus", port="19530")
collection = Collection("face_embeddings")
collection.load()

def search(emb):
    res = collection.search(
        data=[emb.tolist()],
        anns_field="embedding",
        param={"metric_type":"COSINE","params":{"ef":64}},
        limit=1
    )
    if not res[0]:
        return None, 0
    hit = res[0][0]
    return hit.entity.get("identity_id"), hit.score

from pymilvus import connections, Collection

connections.connect(host="milvus", port="19530")
collection = Collection("face_embeddings")
collection.load()

def insert_vectors(identity_id, vectors):
    data = [
        [identity_id for _ in vectors],
        [v.tolist() for v in vectors]
    ]
    collection.insert(data)

