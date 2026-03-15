def recommend_material(topic: str):

    topic = topic.lower()

    if "diabetes" in topic:
        material = "Diabetes therapy brochure"

    elif "cardio" in topic or "heart" in topic:
        material = "Cardiovascular drug information sheet"

    elif "insulin" in topic:
        material = "Insulin usage guide"

    else:
        material = "General product portfolio brochure"

    return {
        "status": "success",
        "recommended_material": material
    }