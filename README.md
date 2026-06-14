# Local Image Generator 🎨

A 100% local AI image generator powered by ComfyUI and Intel Arc B390 GPU (XPU acceleration). No internet, no API key, no cost — generates in ~20 seconds.

## How It Works

    User enters prompt
    → FastAPI builds ComfyUI workflow JSON
    → Submits to ComfyUI API (localhost:8188)
    → ComfyUI generates image on Arc GPU (XPU)
    → Image returned and displayed

## Why This Matters

Solves the recurring problem of free image generation APIs becoming paid or rate-limited (Pollinations, HuggingFace API, fal.ai). Once set up, this runs forever with zero ongoing cost or dependency on external services.

## Tech Stack

| Component | This Project | Production Equivalent |
|---|---|---|
| Image Generation | Stable Diffusion v1.5 via ComfyUI | DALL-E 3 / Stable Diffusion API |
| GPU Acceleration | Intel Arc B390 (XPU) | Cloud GPU instances (A100/H100) |
| Backend | FastAPI | AWS Lambda / Azure Functions |
| UI | Streamlit | React enterprise portal |

## Project Structure

    local-image-gen/
    ├── backend/
    │   ├── main.py       # FastAPI app + endpoints
    │   ├── comfyui.py    # ComfyUI API client + workflow builder
    │   └── config.py     # Settings
    ├── frontend/
    │   └── app.py        # Streamlit UI
    └── requirements.txt

## Prerequisites

- ComfyUI running locally (port 8188) — [ComfyUI-WinPortable-XPU](https://github.com/YanWenKun/ComfyUI-WinPortable-XPU) for Intel Arc GPUs
- Stable Diffusion v1.5 checkpoint installed via ComfyUI Manager

## Run Locally

### Setup
```bash
git clone https://github.com/lordrajesh/local-image-gen.git
cd local-image-gen
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

### Start
```bash
# Make sure ComfyUI is running on localhost:8188 first

# Terminal 1
cd backend && uvicorn main:app --reload

# Terminal 2
cd frontend && streamlit run app.py
```

## Key Concepts Demonstrated
- **Local GPU inference** — Intel Arc XPU acceleration via specialized PyTorch build
- **API-driven image generation** — programmatic ComfyUI workflow construction
- **Workflow-as-code** — visual node graphs translated to JSON payloads
- **Production mapping** — local GPU setup maps to cloud GPU instances at scale