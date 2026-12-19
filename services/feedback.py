def generate_feedback(section_flags, missing_skills, text):
    suggestions = []

    if not section_flags.get("contact"):
        suggestions.append("Add clear contact information including a professional email and phone number.")
    if not section_flags.get("education"):
        suggestions.append("Include an Education section listing your degree, university, and graduation year.")
    if not section_flags.get("skills"):
        suggestions.append("Add a dedicated Technical Skills section so recruiters and ATS parsers can quickly scan your stack.")
    if not section_flags.get("projects"):
        suggestions.append("Add a Projects section with 2-3 hands-on technical projects and measurable outcomes.")
    if not section_flags.get("completeness"):
        suggestions.append("Adjust your resume length (aim for 200 to 800 words) to ensure proper formatting and detail.")

    normalized_text = text.lower()
    if "internship" not in normalized_text and "experience" not in normalized_text:
        suggestions.append("Consider adding internship experience, volunteer work, or practical training.")
    if "certification" not in normalized_text and "certified" not in normalized_text:
        suggestions.append("Include relevant industry certifications to strengthen your profile.")

    for skill in missing_skills[:5]:
        suggestions.append(f"Add '{skill}' to your skills or project descriptions to improve ATS keyword alignment.")

    return suggestions
