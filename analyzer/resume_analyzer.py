import re

SKILLS = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "Git",
    "GitHub",
    "Pandas",
    "PyPDF2",
    "Flask",
    "JSON",
    "REST API",
    "ServiceNow",
    "Salesforce"
]


def analyze_resume(text):

    result = {}

    # Email
    email = re.findall(
        r'[\w\.-]+@[\w\.-]+',
        text
    )

    result["email"] = email[0] if email else "Not Found"

    # Phone
    phone = re.findall(
        r'\b\d{10}\b',
        text
    )

    result["phone"] = phone[0] if phone else "Not Found"

    # Name
    lines = text.split("\n")

    result["name"] = lines[0].strip()

    # Skills
    skills_found = []

    for skill in SKILLS:

        if skill.lower() in text.lower():

            skills_found.append(skill)

    result["skills"] = skills_found

    return result