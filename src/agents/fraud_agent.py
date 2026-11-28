from src.state import ClaimState

def fraud_check_agent(state: ClaimState)-> dict[str, any]:
    """
    Fraud check agent function that processes the claim state and returns a dictionary
    with the updated state and any messages.

    Args:
        state: The current state of the claim.

    Returns:
        A dictionary containing the updated claim state and any messages.
    """
    # Example processing logic
    
    return {
       "messages":[f"fraud check completed for claim {state.claim_id}"],
       "needs_human_review": False,
       "stage": "adjudication"
    }