import pytest
from unittest.mock import patch

from ticket_processor import classify_ticket


VALID_RESPONSE = """
{
    "category": "Delivery",
    "reason": "The customer's order is delayed."
}
"""

INVALID_RESPONSE = """
{
    "category": "Shipping",
    "reason": "The customer's order is delayed."
}
"""


@patch("ticket_processor.generate")
def test_classification_success(mock_generate):

    mock_generate.return_value = VALID_RESPONSE

    result = classify_ticket("My order is delayed")

    assert result.category == "Delivery"
    assert mock_generate.call_count == 1


@patch("ticket_processor.generate")
def test_retry_success(mock_generate):

    mock_generate.side_effect = [
        INVALID_RESPONSE,
        VALID_RESPONSE
    ]

    result = classify_ticket("My order is delayed")

    assert result.category == "Delivery"
    assert mock_generate.call_count == 2


@patch("ticket_processor.generate")
def test_retry_failure(mock_generate):

    mock_generate.return_value = INVALID_RESPONSE

    with pytest.raises(ValueError):
        classify_ticket("My order is delayed", max_retries=2)

    assert mock_generate.call_count == 3


def test_empty_ticket():

    with pytest.raises(ValueError):
        classify_ticket("   ")
