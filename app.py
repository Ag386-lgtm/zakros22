from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import tempfile, os, base64
import ollama
from faster_whisper import WhisperModel
from TTS.api import TTS

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

whisper = WhisperModel("small", device="cuda", compute_type="float16")
tts = TTS("tts_models/en/ljspeech/tacotron2-DDC").to("cuda")

@app.post("/process")
async def process(audio: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as tmp:
        tmp.write(await audio.read())
        tmp_path = tmp.name

    segments, _ = whisper.transcribe(tmp_path)
    user_text = " ".join(s.text for s in segments)

    response = ollama.chat(
        model="gemma3:4b",
        messages=[{"role": "user", "content": user_text}]
    )
    ai_text = response["message"]["content"]

    wav_path = tmp_path + ".wav"
    tts.tts_to_file(text=ai_text, file_path=wav_path)

    with open(wav_path, "rb") as f:
        audio_base64 = base64.b64encode(f.read()).decode()

    os.remove(tmp_path)
    os.remove(wav_path)

    return {"user_text": user_text, "ai_text": ai_text, "audio_base64": audio_base64}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
