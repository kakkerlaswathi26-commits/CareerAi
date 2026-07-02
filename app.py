from flask import Flask, render_template, request
from parsers.pdf_parser import extract_text
from analyzer.resume_analyzer import analyze_resume
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    resume = request.files["resume"]

    filepath = os.path.join(UPLOAD_FOLDER, resume.filename)

    resume.save(filepath)

    text = extract_text(filepath)

    profile = analyze_resume(text)

    return f"""
    <h1>CareerAI Resume Analysis</h1>

    <hr>

    <h3>Name</h3>
    {profile['name']}

    <h3>Email</h3>
    {profile['email']}

    <h3>Phone</h3>
    {profile['phone']}

    <h3>Skills</h3>
    {", ".join(profile['skills'])}
    """


if __name__ == "__main__":
    app.run(debug=True)