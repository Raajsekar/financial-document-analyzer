import re

def analyze_text_simple(text, query=None):
    summary = text[:500] + ("..." if len(text) > 500 else "")
    numbers = re.findall(r"[0-9,.]+", text)
    excerpts = []
    if query:
        for line in text.split("\n"):
            if query.lower() in line.lower():
                excerpts.append(line.strip())
    return {"summary": summary, "numeric_hits": numbers[:10], "excerpts": excerpts}
