import os

import pytest

from product_listing import ProductListingAI


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "live_llm: calls OpenAI; skipped when OPENAI_API_KEY is unset",
    )


@pytest.fixture
def product_ai():
    """Create a product listing AI instance for testing."""
    return ProductListingAI()


def pytest_collection_modifyitems(config, items):
    if os.environ.get("OPENAI_API_KEY"):
        return
    skip_live = pytest.mark.skip(
        reason="OPENAI_API_KEY not set; set it to run live LLM tests.",
    )
    for item in items:
        if item.get_closest_marker("live_llm"):
            item.add_marker(skip_live)
