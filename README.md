# ML in Production — Visual Question Answering API (FastAPI & Docker)

A containerized **Visual Question Answering (VQA)** inference service powered by Hugging Face's multimodal [**ViLT** (`dandelin/vilt-b32-finetuned-vqa`)](https://huggingface.co/dandelin/vilt-b32-finetuned-vqa) model, served via **FastAPI** and packaged with **Docker** and **Docker Compose**.

---

## Features

- **Multimodal VQA Inference:** Accepts an image upload and a natural-language question, returning the predicted answer using `ViltForQuestionAnswering`.
- **Cached Model Loading:** Loads the processor and model once in evaluation mode (`torch.no_grad()`) for fast, memory-efficient inference.
- **Production-Ready API:** Interactive OpenAPI/Swagger documentation at `/docs`, health-check endpoint (`/health`), typed Pydantic responses, and image validation.
- **Containerized Deployment:** Multi-layer cached `Dockerfile` and `compose.yaml` ready for local or cloud deployment.

---

## Project Structure

```text
.
├── README.md
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── requirements.txt
└── app/
    ├── __init__.py
    ├── main.py        # FastAPI routes, request validation, and response schemas
    └── model.py       # ViLT model loader and inference pipeline
```

---

## Quick Start

### Option 1: Run with Docker Compose (Recommended)

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000` (Swagger UI at `http://localhost:8000/docs`).

### Option 2: Run with Docker

```bash
docker build -t vilt-vqa-api .
docker run -p 8000:8000 vilt-vqa-api
```

### Option 3: Run Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## API Usage

### Health Check

```bash
curl http://localhost:8000/health
```

### Ask a Question About an Image (`POST /ask`)

```bash
curl -X POST "http://localhost:8000/ask?text=How%20many%20cats%20are%20there?" \
  -F "image=@sample.jpg"
```

**Example Response:**

```json
{
  "question": "How many cats are there?",
  "answer": "2"
}
```

---

## Configuration

| Environment Variable | Default | Description |
| :--- | :--- | :--- |
| `VILT_MODEL_ID` | `dandelin/vilt-b32-finetuned-vqa` | Hugging Face model identifier loaded by the VQA pipeline. |

---

## Model Reference

- Pretrained model: [`dandelin/vilt-b32-finetuned-vqa`](https://huggingface.co/dandelin/vilt-b32-finetuned-vqa) on Hugging Face Hub.
