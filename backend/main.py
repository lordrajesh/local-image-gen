from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

sys.path.append(os.path.dirname(__file__))
from comfyui import generate_image, get_image_url

app = FastAPI(title="Local Image Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "Local Image Generator running"}


@app.post("/generate")
async def generate(payload: dict):
    prompt = payload.get("prompt", "")
    negative_prompt = payload.get("negative_prompt", "text, watermark")
    width = payload.get("width", 512)
    height = payload.get("height", 512)
    steps = payload.get("steps", 20)

    if not prompt:
        return {"error": "No prompt provided"}

    result = generate_image(prompt, negative_prompt, width, height, steps)

    if "error" in result:
        return result

    image_url = get_image_url(result["filename"], result["subfolder"], result["type"])

    return {
        "image_url": image_url,
        "filename": result["filename"]
    }