# Voice AI Agent

 voice agent يعمل على Google Colab بدون API keys.

## التشغيل على Colab

1. افتح Colab واختر T4 GPU
2. شغّل الأوامر التالية خلية بخلية:

```python
!pip install -q fastrtc[vad,stt,tts] ollama
!apt-get -qq install -y espeak-ng
