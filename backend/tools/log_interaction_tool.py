from models.interaction import Interaction
from datetime import datetime

interactions_db = []


def log_interaction(hcp_name: str, hospital: str, interaction_type: str, notes: str):
    interaction = Interaction(
        hcp_name=hcp_name,
        hospital=hospital,
        interaction_type=interaction_type,
        notes=notes,
        created_at=datetime.now()
    )

    interactions_db.append(interaction)

    return {
    "status": "success",
    "message": "Interaction logged successfully",
    "data": {
        "hcp_name": interaction.hcp_name,
        "hospital": interaction.hospital,
        "interaction_type": interaction.interaction_type,
        "notes": interaction.notes,
        "created_at": str(interaction.created_at)
    }
}