from fastapi import FastAPI, UploadFile, Form
import uvicorn, os, uuid, shutil
from tools import extract_text_from_pdf
from agents import analyze_text_simple
from tasks import analyze_file_task
from db import save_result, get_result

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/analyze")
async def analyze(file: UploadFile, query: str = Form(None)):
    temp_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(temp_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    text = extract_text_from_pdf(temp_path)
    result = analyze_text_simple(text, query)
    save_result("sync", result)
    return result

@app.post("/analyze_async")
async def analyze_async(file: UploadFile, query: str = Form(None)):
    job_id = str(uuid.uuid4())
    temp_path = os.path.join(UPLOAD_DIR, f"{job_id}.pdf")
    with open(temp_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    analyze_file_task.delay(temp_path, query, job_id)
    return {"job_id": job_id}

@app.get("/result/{job_id}")
def get_job(job_id: str):
    result = get_result(job_id)
    if result:
        return {"status": "completed", "result": result}
    return {"status": "pending"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
