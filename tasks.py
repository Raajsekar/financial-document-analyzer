from celery import Celery
from tools import extract_text_from_pdf
from agents import analyze_text_simple
from db import save_result

celery_app = Celery("tasks", broker="redis://localhost:6379/0")

@celery_app.task
def analyze_file_task(path, query, job_id):
    text = extract_text_from_pdf(path)
    result = analyze_text_simple(text, query)
    save_result(job_id, result)
    return result
