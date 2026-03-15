def suggest_followup(notes: str):
    
    if "sample" in notes.lower():
        suggestion = "Provide product samples in next visit"

    elif "data" in notes.lower():
        suggestion = "Share clinical study data with the doctor"

    elif "interested" in notes.lower():
        suggestion = "Schedule follow-up meeting with the HCP"

    else:
        suggestion = "Maintain relationship and plan next visit"

    return {
        "status": "success",
        "followup_suggestion": suggestion
    }