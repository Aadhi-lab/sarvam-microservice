from fastapi import FastAPI, UploadFile, File
from sarvam import SpeechToTextJobClient
import os

app = FastAPI(title="Sarvam Batch Transcription Microservice")

SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")
if not SARVAM_API_KEY:
    raise ValueError("SARVAM_API_KEY not found in environment variables")

client = SpeechToTextJobClient(api_key=SARVAM_API_KEY)

@app.get("/")
def home():
    return {"message": "Sarvam Microservice is running!"}

@app.post("/transcribe-batch")
async def transcribe_batch(file: UploadFile = File(...)):
    job = client.create_job(
        model="saarika:v2",
        with_diarization=True,
    )
    client.upload_file_to_job(job.job_id, file.file)
    client.start_job(job.job_id)
    result = client.wait_for_completion(job.job_id)
    return {
        "job_id": job.job_id,
        "status": result.status,
        "text": result.text,
    }
