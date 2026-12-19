import re


def calculate_resume_score(text, ats_percentage):
    """Calculate a resume score and report which key sections were found."""
    score = 0
    section_flags = {
        "contact": False,
        "education": False,
        "skills": False,
        "projects": False,
        "completeness": False,
    }

    text = (text or "").lower()

    # Contact Information (15 points)
    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    phone_pattern = r"(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]?\d{4,}"
    if re.search(email_pattern, text, re.IGNORECASE) or re.search(phone_pattern, text):
        score += 15
        section_flags["contact"] = True

    # Education Section (15 points)
    education_keywords = ("education", "university", "college", "bachelor", "b.tech", "degree")
    if any(keyword in text for keyword in education_keywords):
        score += 15
        section_flags["education"] = True

    # Skills Section (20 points)
    skills_keywords = ("skills", "technical skills", "technologies")
    if any(keyword in text for keyword in skills_keywords):
        score += 20
        section_flags["skills"] = True

    # Projects Section (20 points)
    projects_keywords = ("projects", "personal projects", "academic projects")
    if any(keyword in text for keyword in projects_keywords):
        score += 20
        section_flags["projects"] = True

    # Resume Completeness (10 points)
    word_count = len(text.split())
    if 150 <= word_count <= 1000:
        score += 10
        section_flags["completeness"] = True

    # ATS Alignment (up to 20 points)
    try:
        ats_percentage = float(ats_percentage)
    except (TypeError, ValueError):
        ats_percentage = 0

    ats_percentage = max(0, min(100, ats_percentage))
    score += int((ats_percentage / 100) * 20)

    return round(score), section_flags
