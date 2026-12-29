import os
from functools import lru_cache
from typing import Tuple

import torch
from PIL import Image
from transformers import ViltForQuestionAnswering, ViltProcessor

MODEL_ID = os.getenv("VILT_MODEL_ID", "dandelin/vilt-b32-finetuned-vqa")


@lru_cache(maxsize=1)
def load_model() -> Tuple[ViltProcessor, ViltForQuestionAnswering]:
    """Load and cache the ViLT processor and VQA model."""
    processor = ViltProcessor.from_pretrained(MODEL_ID)
    model = ViltForQuestionAnswering.from_pretrained(MODEL_ID)
    model.eval()
    return processor, model


def model_pipeline(text: str, image: Image.Image) -> str:
    """Run Visual Question Answering inference on a question and PIL image."""
    processor, model = load_model()
    rgb_image = image.convert("RGB")

    encoding = processor(rgb_image, text, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**encoding)

    idx = outputs.logits.argmax(-1).item()
    return model.config.id2label[idx]