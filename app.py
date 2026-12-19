import os

from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

from database import init_db, save_analysis
from services.ats_checker import check_ats_keywords, load_role_keywords
from services.feedback import generate_feedback
from services.parser import parse_resume
from services.scorer import calculate_resume_score


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key")
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["DATABASE"] = os.path.join(app.instance_path, "resume_analyzer.db")
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
init_db(app.config["DATABASE"])


def allowed_file(filename):
	return "." in filename and filename.rsplit(".", 1)[1].lower() in {"pdf", "docx"}


@app.route("/", methods=["GET"])
def index():
	return render_template("index.html", roles=load_role_keywords().keys())


@app.route("/upload", methods=["POST"])
@app.route("/analyze", methods=["POST"])
def analyze():
	if "resume" not in request.files:
		flash("Please select a resume to upload.")
		return redirect(url_for("index"))

	resume = request.files["resume"]
	if not resume.filename or not allowed_file(resume.filename):
		flash("Please upload a PDF or DOCX file.")
		return redirect(url_for("index"))

	target_role = request.form.get("target_role", "").strip()
	role_keywords = load_role_keywords()
	if target_role not in role_keywords:
		flash("Please select a valid target role.", "error")
		return redirect(url_for("index"))

	filename = secure_filename(resume.filename)
	if not filename:
		flash("Invalid filename.", "error")
		return redirect(url_for("index"))

	file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
	resume.save(file_path)
	resume_text = parse_resume(file_path)
	ats_score, matched_skills, missing_skills = check_ats_keywords(resume_text, target_role)
	resume_score, section_flags = calculate_resume_score(resume_text, ats_score)
	suggestions = generate_feedback(section_flags, missing_skills, resume_text)

	save_analysis(
		app.config["DATABASE"],
		filename,
		target_role,
		resume_score,
		ats_score,
		missing_skills,
		suggestions,
	)

	return render_template(
		"dashboard.html",
		filename=filename,
		target_role=target_role,
		resume_score=resume_score,
		ats_score=ats_score,
		matched_skills=matched_skills,
		missing_skills=missing_skills,
		suggestions=suggestions,
	)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True, use_reloader=False)

