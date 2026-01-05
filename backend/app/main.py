from app.init_milvus import *
from fastapi import FastAPI
from pydantic import BaseModel
from .enroll import enroll

class EnrollReq(BaseModel):
    emp_code: str
    full_name: str
    images_base64: list[str]

app = FastAPI()

@app.post("/enroll")
async def enroll_api(req: EnrollReq):
    identity_id, n = await enroll(req.dict())
    return {"identity_id": identity_id, "inserted": n}
