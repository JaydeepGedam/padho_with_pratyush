
from pydantic import BaseModel, Field
from typing import Literal


class TicketClassification(BaseModel):
    category: Literal[
        "Delivery",
        "Payment",
        "Refund",
        "Technical Issue",
        "Account",
        "Product Quality",
        "Other"
    ]

    reason: str = Field(
        description="Reason for assigning this ticket category"
    )


class TicketUrgency(BaseModel):
    urgency: Literal["Low", "Medium", "High", "Critical"]

    reason: str = Field(
        description="Reason for the assigned urgency level"
    )


class IssueDetails(BaseModel):
    main_issue: str

    product: str | None = None

    important_details: list[str] = Field(
        default_factory=list
    )

    customer_expectation: str | None = None


class CustomerResponse(BaseModel):
    response: str = Field(
        description="Professional and empathetic response to the customer"
    )


class NextAction(BaseModel):
    recommended_action: str

    priority: Literal["Low", "Medium", "High", "Critical"]

    reason: str

    requires_human_intervention: bool

