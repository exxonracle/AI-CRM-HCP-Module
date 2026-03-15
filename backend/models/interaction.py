from pydantic import BaseModel
from datetime import datetime


class Interaction(BaseModel):
    hcp_name: str
    hospital: str
    interaction_type: str
    notes: str
    created_at: datetime