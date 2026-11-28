from src.state import ClaimState

def intake_agent(state: ClaimState) -> dict[str, any]:
    """
    Intake agent function that processes the claim state and returns a dictionary
    with the updated state and any messages.

    Args:
        state: The current state of the claim.

    Returns:
        A dictionary containing the updated claim state and any messages.
    """
    # Example processing logic
    
    return {
       "messages":[f"intake completed for claim {state.claim_id}"],
       "extracted_data": {"intake_verified": True},
       "stage": "damage_assessment"
    }