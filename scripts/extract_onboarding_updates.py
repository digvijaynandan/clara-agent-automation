def extract_onboarding_updates(transcript):

    updates = {}

    text = transcript.lower()

    if "8am" in text and "6pm" in text:
        updates["business_hours"] = {
            "days": "Monday-Friday",
            "start": "08:00",
            "end": "18:00",
            "timezone": "unknown"
        }

    if "phone tree" in text:
        updates["emergency_routing_rules"] = "transfer to phone tree"

    if "extinguisher" in text:
        updates["services_supported"] = ["extinguisher maintenance"]

    return updates