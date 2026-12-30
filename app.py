from fastrtc import Stream, ReplyOnPause, get_stt_model, get_tts_model
import numpy as np
import ollama

stt_model = get_stt_model()
tts_model = get_tts_model()

def talk(audio: tuple[int, np.ndarray]):
    prompt = stt_model.stt(audio)
    response = ollama.chat(
        model="gemma3:4b",
        messages=[{"role": "user", "content": prompt}]
    )
    reply_text = response["message"]["content"]
    for audio_chunk in tts_model.stream_tts_sync(reply_text):
        yield audio_chunk

stream = Stream(
    handler=ReplyOnPause(talk),
    modality="audio",
    mode="send-receive",
    rtc_configuration={
        "iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]
    }
)

stream.ui.launch(share=True)
