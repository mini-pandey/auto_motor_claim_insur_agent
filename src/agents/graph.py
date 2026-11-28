from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from src.agents import(
    intake_agent,
    damage_agent, 
    human_review,
    adjudication_agent,
    fraud_agent
    )

from src.agents.routing import route_after_fraud
from src.state import ClaimState
def build_graph():
    builder = StateGraph(ClaimState)
   
    builder.add_node("intake_agent", intake_agent.intake_agent)
    builder.add_node("damage_agent", damage_agent.damage_agent)
    builder.add_node("fraud_check_agent", fraud_agent.fraud_check_agent)
    builder.add_node("human_review", human_review.human_review)
    builder.add_node("adjudication_agent", adjudication_agent.adjudication_agent)
    builder.add_edge(START, "intake_agent")
    builder.add_edge("intake_agent", "damage_agent")
    builder.add_edge("damage_agent", "fraud_check_agent")
    builder.add_conditional_edges("fraud_check_agent", route_after_fraud,{"human_review":"human_review","adjudication":"adjudication_agent"})
    builder.add_conditional_edges("human_review",  lambda state:"adjudication_agent" if state.human_verdict == "not_fraud" else "END")
    builder.add_edge("adjudication_agent", END)
    builder.add_edge("human_review", END)
    
    
    checkpointer = InMemorySaver()
    return builder.compile(checkpointer=checkpointer)

