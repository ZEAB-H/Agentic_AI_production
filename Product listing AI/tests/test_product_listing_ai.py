import time

import pytest
from pydantic import ValidationError

from product_listing import Product, ProductListingAI


@pytest.mark.live_llm
class TestProductListingAI:
    def test_schema_validation(self, product_ai):
        """Test that output conforms to Product schema."""
        description = "Two kilos of fresh tomatoes"

        result = product_ai.generate_product_listing(description)

        assert isinstance(result, Product)

        assert isinstance(result.name, str)
        assert isinstance(result.price, float)
        assert isinstance(result.features, list)
        assert isinstance(result.category, str)

        assert all(isinstance(feature, str) for feature in result.features)

        assert len(result.name) > 0
        assert result.price > 0
        assert len(result.features) > 0
        assert len(result.category) > 0

    def test_content_relevance(self, product_ai):
        """Test that generated content is relevant to input description."""
        test_cases = [
            {
                "description": "Fresh organic apples from local farm",
                "expected_keywords": ["apple", "organic", "fresh"],
                "expected_category": "Grocery",
            },
            {
                "description": "Cold brew coffee concentrate",
                "expected_keywords": ["coffee", "brew", "concentrate"],
                "expected_category": "Beverages",
            },
            {
                "description": "Greek yogurt with honey",
                "expected_keywords": ["yogurt", "greek", "honey"],
                "expected_category": "Dairy",
            },
        ]

        for case in test_cases:
            result = product_ai.generate_product_listing(case["description"])

            name_lower = result.name.lower()
            assert any(keyword in name_lower for keyword in case["expected_keywords"])

            assert result.category == case["expected_category"]

            features_text = " ".join(result.features).lower()
            assert any(
                keyword in features_text for keyword in case["expected_keywords"]
            )

    def test_price_reasonableness(self, product_ai):
        """Test that generated prices are reasonable."""
        test_cases = [
            ("Single banana", 0.1, 2.0),
            ("Premium olive oil 500ml", 8.0, 50.0),
            ("Organic grass-fed beef 1kg", 15.0, 100.0),
        ]

        for description, min_price, max_price in test_cases:
            result = product_ai.generate_product_listing(description)

            assert min_price <= result.price <= max_price, (
                f"Price {result.price} not in range [{min_price}, {max_price}] "
                f"for {description}"
            )

            assert round(result.price, 2) == result.price

    def test_feature_quality(self, product_ai):
        """Test that generated features are meaningful and appropriate."""
        description = "Artisanal sourdough bread"

        result = product_ai.generate_product_listing(description)

        assert 2 <= len(result.features) <= 8, (
            f"Expected 2-8 features, got {len(result.features)}"
        )

        for feature in result.features:
            assert len(feature.split()) >= 2, f"Feature '{feature}' too short"
            assert len(feature) <= 100, f"Feature '{feature}' too long"

        assert len(result.features) == len(set(result.features))

        bread_keywords = [
            "bread",
            "sourdough",
            "artisanal",
            "bake",
            "crust",
            "texture",
            "flavor",
        ]
        features_text = " ".join(result.features).lower()
        keyword_matches = sum(
            1 for keyword in bread_keywords if keyword in features_text
        )
        assert keyword_matches >= 1, "Features should mention bread-related terms"

    def test_category_constraints(self, product_ai):
        """Test that AI respects predefined category constraints."""
        valid_categories = ["Beverages", "Dairy", "Grocery"]

        test_descriptions = [
            "Fresh orange juice",
            "Whole milk",
            "Canned tomatoes",
            "Sparkling water",
            "Cheese slices",
            "Pasta noodles",
        ]

        for description in test_descriptions:
            result = product_ai.generate_product_listing(description)

            assert result.category in valid_categories, (
                f"Invalid category '{result.category}' for '{description}'"
            )

    def test_edge_cases(self, product_ai):
        """Test AI behavior with edge cases."""
        edge_cases = [
            "",
            "   ",
            "x",
            "a" * 500,
            "??????? unknown product ???????",
            "123456789",
        ]

        for description in edge_cases:
            try:
                result = product_ai.generate_product_listing(description)

                assert isinstance(result, Product)
                assert len(result.name) > 0
                assert result.price > 0
                assert len(result.features) > 0
                assert result.category in ["Beverages", "Dairy", "Grocery"]

            except Exception as e:
                assert isinstance(e, (ValueError, ValidationError))

    def test_consistency(self, product_ai):
        """Test that similar inputs produce consistent results."""
        similar_descriptions = [
            "Fresh red tomatoes",
            "Ripe red tomatoes",
            "Fresh tomatoes, red variety",
        ]

        results = [
            product_ai.generate_product_listing(desc) for desc in similar_descriptions
        ]

        categories = [result.category for result in results]
        assert len(set(categories)) == 1, f"Expected same category, got {categories}"

        prices = [result.price for result in results]
        price_range = max(prices) - min(prices)
        avg_price = sum(prices) / len(prices)
        assert price_range / avg_price <= 0.5, f"Price variation too high: {prices}"

        names = [result.name.lower() for result in results]
        assert all("tomato" in name for name in names)

    def test_response_time(self, product_ai):
        """Test that AI responds within acceptable time limits."""
        description = "Organic free-range chicken breast"

        start_time = time.time()
        result = product_ai.generate_product_listing(description)
        end_time = time.time()

        response_time = end_time - start_time

        assert response_time < 10.0, (
            f"Response took {response_time:.2f} seconds, expected < 10s"
        )

        assert isinstance(result, Product)


def test_product_listing_ai_instantiation():
    """Smoke test: class constructs without calling the API or a real env key."""
    ai = ProductListingAI(openai_api_key="sk-offline-smoke-test-not-used")
    assert ai.model is not None
    assert ai.chain is not None
