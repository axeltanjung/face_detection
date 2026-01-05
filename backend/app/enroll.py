import uuid
from .utils import decode_base64_image
from .face_engine import extract_embedding
from .vector_store import insert_vectors
from .pg import upsert_identity

MIN_QUALITY = 0.3      # buang blur/occluded
MAX_DUP_SIM = 0.88     # anti-duplicate person

async def enroll(payload):
    emp_code = payload["emp_code"]
    full_name = payload["full_name"]
    images = payload["images_base64"]

    # 1) upsert master identity
    identity_id = upsert_identity(emp_code, full_name)

    vectors = []
    for b64 in images:
        img = decode_base64_image(b64)
        emb, face = extract_embedding(img)

        if emb is None:
            continue

        # basic quality gate (InsightFace menyediakan det_score)
        if getattr(face, "det_score", 1.0) < MIN_QUALITY:
            continue

        vectors.append(emb)

    if not vectors:
        raise ValueError("No valid face detected")

    # 2) anti-duplicate (optional but recommended)
    # cek apakah mirip orang lain (bukan identity_id ini)
    # -> kalau > MAX_DUP_SIM, tolak / minta verifikasi manual

    # 3) insert to Milvus
    insert_vectors(identity_id, vectors)

    return identity_id, len(vectors)
