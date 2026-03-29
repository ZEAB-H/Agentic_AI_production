from typing import Optional

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from product_listing.models import Product


class ProductListingAI:
    def __init__(self, *, openai_api_key: Optional[str] = None) -> None:
        # Pass explicit key only when needed (e.g. offline smoke tests). Otherwise
        # ChatOpenAI reads OPENAI_API_KEY from the environment.
        model_kwargs = {"model": "gpt-4o-mini", "temperature": 0}
        if openai_api_key is not None:
            model_kwargs["openai_api_key"] = openai_api_key
        self.model = ChatOpenAI(**model_kwargs)
        self.prompt = ChatPromptTemplate.from_template(
            "Generate product information for: {description}"
        )
        self.chain = self.prompt | self.model.with_structured_output(Product)

    def generate_product_listing(self, description: str) -> Product:
        """Generate structured product listing from description."""
        return self.chain.invoke({"description": description})
