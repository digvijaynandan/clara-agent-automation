import streamlit as st
import sys
sys.path.append("scripts")

from extract_demo_data import extract_demo_data
from generate_prompt import generate_prompt
from transcribe_media import transcribe_file

st.title("Clara AI Agent Generator")

st.write("Upload a demo call transcript to generate an AI voice agent.")

uploaded_file = st.file_uploader("Upload Transcript", type="txt")
uploaded_file = st.file_uploader(
    "Upload Transcript / Audio / Video",
    type=["txt", "mp3", "wav", "mp4", "mov"]
)
uploaded_file = st.file_uploader(
    "Upload Transcript / Audio / Video",
    type=["txt", "mp3", "wav", "mp4", "mov"],
    key="file_upload_1"
)

if uploaded_file:

    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "txt":
        transcript = uploaded_file.read().decode()

    else:
        st.info("Transcribing audio/video...")
        transcript = transcribe_file(uploaded_file)