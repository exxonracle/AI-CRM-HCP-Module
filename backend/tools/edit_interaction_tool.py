from tools.log_interaction_tool import interactions_db


def edit_interaction(index: int, notes: str):
    if index < 0 or index >= len(interactions_db):
        return {
            "status": "error",
            "message": "Interaction not found"
        }

    interactions_db[index].notes = notes

    return {
        "status": "success",
        "message": "Interaction updated successfully",
        "data": interactions_db[index]
    }