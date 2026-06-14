import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="Local Image Generator", page_icon="🎨", layout="wide")
st.title("🎨 Local Image Generator")
st.caption("Powered by ComfyUI + Intel Arc B390 GPU — 100% local, no internet needed")

prompt = st.text_area("Describe your image:", placeholder="a majestic dragon flying over mountains, fantasy art")
negative_prompt = st.text_input("Negative prompt (what to avoid):", value="text, watermark, blurry")

col1, col2, col3 = st.columns(3)
with col1:
    width = st.selectbox("Width:", [384, 512, 640, 768], index=1)
with col2:
    height = st.selectbox("Height:", [384, 512, 640, 768], index=1)
with col3:
    steps = st.slider("Steps:", min_value=10, max_value=40, value=20)

if st.button("🎨 Generate", type="primary") and prompt:
    with st.spinner("Generating on Arc GPU..."):
        response = requests.post(
            f"{BACKEND_URL}/generate",
            json={
                "prompt": prompt,
                "negative_prompt": negative_prompt,
                "width": width,
                "height": height,
                "steps": steps
            },
            timeout=120
        )
        result = response.json()

    if "error" in result:
        st.error(result["error"])
    else:
        image_response = requests.get(result["image_url"])
        st.image(image_response.content, use_container_width=True)
        st.caption(f"Saved as: {result['filename']}")