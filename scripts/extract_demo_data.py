import re

def extract_demo_data(transcript):

    data = {
        "company_name": "",
        "business_hours": {},
        "services_supported": [],
        "emergency_definition": [],
        "questions_or_unknowns": []
    }

    text = transcript.lower()

    # company name
    match = re.search(r"company name is ([a-zA-Z ]+)", text)
    if match:
        data["company_name"] = match.group(1).strip()

    # business hours
    if "9am" in text and "5pm" in text:
        data["business_hours"] = {
            "days": "Monday-Friday",
            "start": "09:00",
            "end": "17:00",
            "timezone": "unknown"
        }

    # services
    if "sprinkler" in text:
        data["services_supported"].append("sprinkler services")

    if "fire alarm" in text:
        data["services_supported"].append("fire alarm services")

    # emergency
    if "sprinkler leak" in text:
        data["emergency_definition"].append("sprinkler leak")

    if data["company_name"] == "":
        data["questions_or_unknowns"].append("company name missing")

    return data