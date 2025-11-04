# Sarvam AI Batch Transcription Microservice

A minimal FastAPI-based microservice that uses the **Sarvam AI Python SDK** to handle long-form audio/video transcription jobs (batch mode).

## 🚀 Features
- Uses Sarvam's Python SDK (`speech_to_text_job.create_job`)
- Supports diarization and long audio
- Simple REST API you can call from any JavaScript/TypeScript app

## 🧩 API Endpoints
### `POST /transcribe-batch`
Upload an audio or video file:
```bash
curl -X POST -F "file=@example.mp3" https://your-service.onrender.com/transcribe-batch
