import io

from fastapi import FastAPI, File, HTTPException, Query, UploadFile
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel

from app.model import MODEL_ID, model_pipeline

app = FastAPI(
    title="ViLT Visual Question Answering API",
    description="Production-ready FastAPI service serving the Hugging Face ViLT VQA model in Docker.",
    version="1.0.0",
)


class AnswerResponse(BaseModel):
    question: str
    answer: str


@app.get("/")
def read_root():
    return {
        "service": "ViLT Visual Question Answering API",
        "model": MODEL_ID,
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ask", response_model=AnswerResponse)
async def ask(
    text: str = Query(..., min_length=1, description="Question about the uploaded image."),
    image: UploadFile = File(..., description="Image file (JPEG, PNG, etc.)."),
):
    content = await image.read()
    try:
        pil_image = Image.open(io.BytesIO(content))
    except UnidentifiedImageError as exc:
        raise HTTPException(status_code=400, detail="Invalid or unsupported image file.") from exc

    answer = model_pipeline(text, pil_image)
    return AnswerResponse(question=text, answer=answer)