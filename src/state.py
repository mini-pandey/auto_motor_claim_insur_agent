from datetime import date
from typing import  Annotated, Any, Literal
import operator
from pydantic import BaseModel, Field, model_validator

def merge_dicts(left:dict[str, Any], right:dict[str, Any]) -> dict[str, Any]:
  """Merge two dictionaries into a new dictionary without mutating inputs.

    Keys from ``left`` come first, and matching keys in ``right`` overwrite
    values from ``left``.

    Args:
        left: Existing dictionary state from prior steps.
        right: New dictionary update returned by a node or function.

    Returns:
        A new dictionary containing the combined key-value pairs.
    """
  return {**(left or {}), **(right or {})}

class DamageAssement(BaseModel):
  part_name: str
  severity : Literal["minor", "moderate", "severe"]
  estimated_cost: float = Field(ge=0)

class ClaimState(BaseModel):
    claim_id: str
    policy_number: str = Field(min_length = 3)
    incident_date: date 
    report_date: date = Field(default_factory=date.today)
    stage : Literal["intake", "damage_assessment", "fraud_check", "adjudication", "human_review", "completed"]
    messages: Annotated[list[str], operator.add] = Field(default_factory= list)
    extracted_data: Annotated[dict[str, Any], merge_dicts] = Field(default_factory= dict)
    damage_items : Annotated[list[DamageAssement], operator.add] = Field(default_factory= list) 
    fraud_flag: Annotated[list[str], operator.add] = Field(default_factory= list)
    estimated_amount : float = Field(default= 0.0, ge=0)
    needs_human_review : bool = Field(default= False)
    human_verdict : Literal["fraud", "not_fraud"] = Field(default= "not_fraud")
    retry_count: int = Field(default =0, ge=0)

    @model_validator(mode="after")
    def check_dates(self) -> "ClaimState":
        if self.incident_date > date.today():
            raise ValueError("incident_date cannot be in the future")
        if self.report_date < self.incident_date:
            raise ValueError("report_date cannot be before incident_date")
        return self

    