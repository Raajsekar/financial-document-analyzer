import PyPDF2

def extract_text_from_pdf(path):
    text = """""
    try:
        with open(path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() or ""
    except Exception as e:
        text = f"[Error extracting text: {e}]"
    return text
