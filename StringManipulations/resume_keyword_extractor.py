def extract_keywords(resume_text, required_keywords):
    found_keywords = []
    normalized_text = resume_text.lower()

    for keyword in required_keywords:
        if keyword.lower() in normalized_text:
            found_keywords.append(keyword)

    return found_keywords


resume_text = "John has experience in Python, Django, and React."
required_keywords = ["Python", "Django", "Java"]

print(extract_keywords(resume_text, required_keywords))
