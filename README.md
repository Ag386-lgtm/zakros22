# Voice AI Site

موقع يتيح التحدث مع الذكاء الاصطناعي بصوتك من المتصفح.

## التشغيل

1. ارفع الملفات إلى GitHub
2. افتح Colab واختر T4 GPU
3. شغّل:

```python
!git clone https://github.com/اسم-حسابك/voice-ai-site.git
%cd voice-ai-site
!pip install -q -r requirements.txt
!curl -fsSL https://ollama.com/install.sh | sh
!nohup ollama serve &
!sleep 5
!ollama pull gemma3:4b
!nohup python app.py &
