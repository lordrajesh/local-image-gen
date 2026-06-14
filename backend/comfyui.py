import requests
import json
import uuid
import time

from config import COMFYUI_URL, CHECKPOINT_NAME


def build_workflow(prompt: str, negative_prompt: str, width: int, height: int, steps: int) -> dict:
    """
    Build a ComfyUI workflow JSON — same structure as the visual graph,
    but as code. This is what gets sent to ComfyUI's API.
    """
    return {
        "3": {
            "class_type": "KSampler",
            "inputs": {
                "seed": int(time.time()),
                "steps": steps,
                "cfg": 8.0,
                "sampler_name": "euler",
                "scheduler": "normal",
                "denoise": 1.0,
                "model": ["4", 0],
                "positive": ["6", 0],
                "negative": ["7", 0],
                "latent_image": ["5", 0]
            }
        },
        "4": {
            "class_type": "CheckpointLoaderSimple",
            "inputs": {
                "ckpt_name": CHECKPOINT_NAME
            }
        },
        "5": {
            "class_type": "EmptyLatentImage",
            "inputs": {
                "width": width,
                "height": height,
                "batch_size": 1
            }
        },
        "6": {
            "class_type": "CLIPTextEncode",
            "inputs": {
                "text": prompt,
                "clip": ["4", 1]
            }
        },
        "7": {
            "class_type": "CLIPTextEncode",
            "inputs": {
                "text": negative_prompt,
                "clip": ["4", 1]
            }
        },
        "8": {
            "class_type": "VAEDecode",
            "inputs": {
                "samples": ["3", 0],
                "vae": ["4", 2]
            }
        },
        "9": {
            "class_type": "SaveImage",
            "inputs": {
                "filename_prefix": "generated",
                "images": ["8", 0]
            }
        }
    }


def generate_image(prompt: str, negative_prompt: str = "text, watermark", width: int = 512, height: int = 512, steps: int = 20) -> dict:
    """
    Send workflow to ComfyUI, wait for completion, return image filename.
    """
    workflow = build_workflow(prompt, negative_prompt, width, height, steps)
    client_id = str(uuid.uuid4())

    # Submit the workflow
    response = requests.post(
        f"{COMFYUI_URL}/prompt",
        json={"prompt": workflow, "client_id": client_id}
    )

    if response.status_code != 200:
        return {"error": f"ComfyUI error: {response.text}"}

    prompt_id = response.json()["prompt_id"]

    # Poll for completion
    while True:
        history = requests.get(f"{COMFYUI_URL}/history/{prompt_id}").json()
        if prompt_id in history:
            outputs = history[prompt_id]["outputs"]
            for node_id, node_output in outputs.items():
                if "images" in node_output:
                    image_info = node_output["images"][0]
                    return {
                        "filename": image_info["filename"],
                        "subfolder": image_info.get("subfolder", ""),
                        "type": image_info.get("type", "output")
                    }
        time.sleep(1)


def get_image_url(filename: str, subfolder: str = "", img_type: str = "output") -> str:
    """Build the URL to fetch the generated image from ComfyUI."""
    params = f"filename={filename}&subfolder={subfolder}&type={img_type}"
    return f"{COMFYUI_URL}/view?{params}"