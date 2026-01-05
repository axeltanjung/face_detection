import time
from .utils import decode_base64_image
from .face_engine import extract_embedding
from .vector_store import search
from .config import RECOG_THRESHOLD

async def handle(ws):
    await ws.accept()
    last = 0

    while True:
        data = await ws.receive_json()
        if time.time() - last < 0.2:
            continue
        last = time.time()

        img = decode_base64_image(data["frame_base64"])
        emb, face = extract_embedding(img)

        if emb is None:
            await ws.send_json({"status":"no_face"})
            continue

        identity, score = search(emb)

        if identity and score >= RECOG_THRESHOLD:
            await ws.send_json({"status":"recognized","name":identity,"confidence":float(score)})
        else:
            await ws.send_json({"status":"unknown","confidence":float(score) if score else 0.0})
