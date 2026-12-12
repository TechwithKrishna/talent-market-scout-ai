
from graph import talent_market_graph
from nodes import validate_request_node


def test_valid_request():
    """Check that a complete request passes validation."""

    state = {
        "user_request": "Analyze Data Scientist jobs in Delhi.",
        "job_title": "Data Scientist",
        "location": "Delhi, India",
        "experience_level": "Entry Level",
    }

    result = validate_request_node(state)

    assert result["clarification_needed"] is False
    assert result["status"] == "request_validated"


def test_missing_job_title():
    """Check that missing job title triggers clarification."""

    state = {
        "user_request": "Analyze jobs in Delhi.",
        "job_title": "",
        "location": "Delhi, India",
    }

    result = validate_request_node(state)

    assert result["clarification_needed"] is True
    assert "job title" in result["clarification_question"]


def test_missing_location():
    """Check that missing location triggers clarification."""

    state = {
        "user_request": "Analyze Data Scientist jobs.",
        "job_title": "Data Scientist",
        "location": "",
    }

    result = validate_request_node(state)

    assert result["clarification_needed"] is True
    assert "location" in result["clarification_question"]


def test_graph_pauses_for_missing_information():
    """Check that LangGraph pauses for human clarification."""

    config = {
        "configurable": {
            "thread_id": "test-graph-001",
        }
    }

    initial_state = {
        "user_request": "Analyze technology jobs.",
        "job_title": "",
        "location": "",
        "experience_level": "Entry Level",
        "job_results": [],
        "errors": [],
        "status": "started",
    }

    result = talent_market_graph.invoke(
        initial_state,
        config=config,
    )

    assert "__interrupt__" in result
    assert len(result["__interrupt__"]) > 0

    interruption = result["__interrupt__"][0]

    assert "message" in interruption.value
