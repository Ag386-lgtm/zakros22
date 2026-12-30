const startBtn = document.getElementById('startBtn');
const stopBtn = document.getElementById('stopBtn');
const statusEl = document.getElementById('status');
const transcriptEl = document.getElementById('transcript');

let mediaRecorder = null;
let audioChunks = [];
let stream = null;

startBtn.addEventListener('click', startCall);
stopBtn.addEventListener('click', stopCall);

async function startCall() {
  try {
    stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);
    audioChunks = [];

    mediaRecorder.ondataavailable = (e) => audioChunks.push(e.data);
    mediaRecorder.onstop = sendAudio;

    mediaRecorder.start();
    statusEl.textContent = '🔴 جاري التسجيل... تحدث الآن';
    startBtn.disabled = true;
    stopBtn.disabled = false;
  } catch (err) {
    statusEl.textContent = '❌ لا يمكن الوصول للميكروفون: ' + err.message;
  }
}

function stopCall() {
  if (mediaRecorder && mediaRecorder.state !== 'inactive') {
    mediaRecorder.stop();
    stream.getTracks().forEach(t => t.stop());
  }
  startBtn.disabled = false;
  stopBtn.disabled = true;
}

async function sendAudio() {
  statusEl.textContent = '⏳ جاري إرسال الصوت...';
  const blob = new Blob(audioChunks, { type: 'audio/webm' });
  const formData = new FormData();
  formData.append('audio', blob, 'recording.webm');

  try {
    const response = await fetch('http://localhost:8000/process', {
      method: 'POST',
      body: formData
    });
    const result = await response.json();
    transcriptEl.textContent += `\n🧑 أنت: ${result.user_text}\n🤖 AI: ${result.ai_text}\n`;
    statusEl.textContent = '✅ تم الرد';

    if (result.audio_base64) {
      const audio = new Audio('data:audio/wav;base64,' + result.audio_base64);
      audio.play();
    }
  } catch (err) {
    statusEl.textContent = '❌ خطأ في الاتصال: ' + err.message;
  }
}
