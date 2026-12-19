import json
import os
import re


def load_role_keywords(json_path=None):
    """Load the dictionary mapping job roles to required skills."""
    if json_path is None:
        json_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "role_keywords.json")
    with open(json_path, "r", encoding="utf-8") as file:
        return json.load(file)


def check_ats_keywords(text, target_role):
    """Compare resume text against keywords required for a target role."""
    role_keywords = load_role_keywords()
    role_data = role_keywords.get(target_role, {})
    required_keywords = role_data.get("core_skills", []) if isinstance(role_data, dict) else role_data

    cleaned_text = re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()

    matched_skills = []
    missing_skills = []

    for skill in required_keywords:
        cleaned_skill = re.sub(r"[^a-z0-9]+", " ", str(skill).lower()).strip()
        if not cleaned_skill:
            continue

        pattern = r"(?<!\w)" + re.escape(cleaned_skill).replace(r"\ ", r"\s+") + r"(?!\w)"
        if re.search(pattern, cleaned_text):
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    ats_score = round((len(matched_skills) / len(required_keywords)) * 100) if required_keywords else 0
    return ats_score, matched_skills, missing_skills
