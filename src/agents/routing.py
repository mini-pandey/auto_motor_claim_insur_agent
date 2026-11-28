from src.state import ClaimState

def route_after_fraud(state: ClaimState)-> dict[str, any]:
    """
    Routing function that determines the next stage after fraud check.

    Args:
        state: The current state of the claim.

    Returns:
        A dictionary containing the updated claim state and any messages.
    """
    if state.needs_human_review or state.fraud_flag:
        return "human_review"
    
    return "adjudication"