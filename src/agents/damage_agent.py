from src.state import ClaimState

def damage_agent(state: ClaimState) -> dict[str, any]:
    """
    Damage agent function that processes the claim state and returns a dictionary
    with the updated state and any messages.

    Args:
        state: The current state of the claim.

    Returns:
        A dictionary containing the updated claim state and any messages.
    """
    # Example processing logic
    
    return {
       "messages":[f"damage assessment completed for claim {state.claim_id}"],
       "damage_items": [{"part_name": "door", "severity": "moderate", "estimated_cost": 500.0}],
       "stage": "fraud_check"
    }