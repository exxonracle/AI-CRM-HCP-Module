from langgraph.graph import StateGraph
from typing import TypedDict

from tools.log_interaction_tool import log_interaction
from tools.edit_interaction_tool import edit_interaction
from tools.followup_tool import suggest_followup
from tools.hcp_history_tool import get_hcp_history
from tools.material_recommendation_tool import recommend_material


class AgentState(TypedDict):
    input: str
    output: str


def agent_node(state: AgentState):

    user_input = state["input"].lower()

    if "log interaction" in user_input:
        result = log_interaction(
            "Dr Sharma",
            "Apollo Hospital",
            "visit",
            "Discussed diabetes drug"
        )

    elif "edit interaction" in user_input:
        result = edit_interaction(0, "Doctor requested samples")

    elif "history" in user_input:
        result = get_hcp_history("Dr Sharma")

    elif "followup" in user_input:
        result = suggest_followup("Doctor interested in product")

    elif "material" in user_input:
        result = recommend_material("diabetes")

    else:
        result = {"message": "Sorry, I could not understand the request"}

    return {"output": str(result)}


workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)

workflow.set_entry_point("agent")

workflow.set_finish_point("agent")

agent_graph = workflow.compile()