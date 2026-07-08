from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = "change-this-secret"
UPLOAD_FOLDER = "uploads"
ALLOWED = {"pdf"}
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

courses = [
 {"title":"Python Foundations","level":"Beginner","lessons":["Variables & data types","Conditions & loops","Functions","Lists, tuples, dictionaries"],"link":"https://docs.python.org/3/tutorial/"},
 {"title":"Data Analysis","level":"Intermediate","lessons":["NumPy","Pandas","Data cleaning","Visualization"],"link":"https://pandas.pydata.org/docs/getting_started/intro_tutorials/"},
 {"title":"Data Science","level":"Advanced","lessons":["Statistics","Machine Learning","Projects","Deployment"],"link":"https://scikit-learn.org/stable/getting_started.html"}
]

def allowed(name):
    return "." in name and name.rsplit(".",1)[1].lower() in ALLOWED

@app.route("/")
def home():
    pdfs = [f for f in os.listdir(app.config["UPLOAD_FOLDER"]) if allowed(f)]
    return render_template("index.html", courses=courses, pdfs=pdfs)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("pdf")
    if not file or file.filename == "":
        flash("Please select a PDF file.")
    elif not allowed(file.filename):
        flash("Only PDF files are allowed.")
    else:
        name = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], name))
        flash("PDF uploaded successfully.")
    return redirect(url_for("home"))

@app.route("/pdf/<path:name>")
def pdf(name):
    return send_from_directory(app.config["UPLOAD_FOLDER"], name)

if __name__ == "__main__":
    app.run(debug=True)
