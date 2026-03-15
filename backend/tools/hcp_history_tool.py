from tools.log_interaction_tool import interactions_db


def get_hcp_history(hcp_name: str):

    history = [
        interaction for interaction in interactions_db
        if interaction.hcp_name.lower() == hcp_name.lower()
    ]

    return {
        "status": "success",
        "hcp_name": hcp_name,
        "interactions": history
    }