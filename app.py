from flask import Flask, render_template, request
from PyPDF2 import PdfReader
import re

app = Flask(__name__)

def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text.lower()

@app.route("/", methods=["GET", "POST"])
def home():

    score = None
    missing_keywords = []

    if request.method == "POST":

        resume = request.files["resume"]
        job_desc = request.form["jobdesc"]

        resume_text = extract_text(resume)

        words = set(
            re.findall(r'\b[a-zA-Z]+\b',
            job_desc.lower())
        )

        matched = []

        for word in words:
            if word in resume_text:
                matched.append(word)
            else:
                missing_keywords.append(word)

        score = round(
            (len(matched)/len(words))*100
        ) if words else 0

    return render_template(
        "index.html",
        score=score,
        missing=missing_keywords
    )
if __name__ == "__main__":
    app.run(debug=True)
    