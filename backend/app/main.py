from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .enroll import enroll
from .stream import handle

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EnrollReq(BaseModel):
    emp_code: str
    full_name: str
    images_base64: list[str]

@app.post("/enroll")
async def enroll_api(req: EnrollReq):
    identity_id, n = await enroll(req.dict())
    return {"identity_id": identity_id, "inserted": n}

@app.websocket("/stream")
async def stream_ws(ws: WebSocket):
    await handle(ws)

@app.get("/health")
async def health():
    return {"status": "ok"}
