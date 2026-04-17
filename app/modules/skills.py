import re

def extract_skills(text):
    text = text.lower()
    skills = set()

    words = re.findall(r"\b[a-zA-Z]+\b", text)
    for w in words:
        if len(w) > 3:
            skills.add(w)

    return skills
