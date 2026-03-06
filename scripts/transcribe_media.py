import whisper
import subprocess
import tempfile
import os

model = whisper.load_model("base")

def transcribe_file(uploaded_file):

    suffix = uploaded_file.name.split(".")[-1]

    with tempfile.NamedTemporaryFile(delete=False, suffix="."+suffix) as tmp:
        tmp.write(uploaded_file.read())
        input_path = tmp.name

    # if video → extract audio using ffmpeg
    if suffix in ["mp4", "mov", "avi", "mkv"]:
        audio_path = input_path + ".wav"

        subprocess.run([
            "ffmpeg",
            "-i", input_path,
            "-ar", "16000",
            "-ac", "1",
            audio_path
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        input_path = audio_path

    result = model.transcribe(input_path)

    return result["text"]