from src.state import ClaimState

def human_review(state: ClaimState) -> dict[str, any]:
    """
    Function to handle human review of a claim.

    Args:
        state: The current state of the claim.

    Returns:
        A dictionary containing the updated claim state and any messages.
    """
    # Simulate human review process
    if state.fraud_flag:
        return {
            "messages": [f"Claim {state.claim_id} confirmed as fraudulent after human review."],
            "stage": "completed",
            "human_verdict": "fraud"
        }
    
    return {
            "messages": [f"Claim {state.claim_id} cleared after human review."],
            "stage": "adjudication",
            "human_verdict": "not_fraud"
        }