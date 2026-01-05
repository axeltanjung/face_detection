from insightface.app import FaceAnalysis
import cv2

app = FaceAnalysis(name="buffalo_l")
app.prepare(ctx_id=0, det_size=(640,640))

def extract_embedding(img):
    faces = app.get(img)
    if not faces:
        return None, None

    face = faces[0]
    aligned = face.normed_embedding  # InsightFace auto-align internally
    return aligned, face  # Return face object for access to det_score and bbox
