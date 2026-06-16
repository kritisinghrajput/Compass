from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from django.conf import settings


@dataclass(slots=True)
class AIResponse:
    provider: str
    model: str
    payload: Any


class BaseResearchAIClient:
    provider_name = "base"
    model_name = "mock"

    @property
    def provider(self) -> str:
        return self.provider_name

    @property
    def model(self) -> str:
        return self.model_name

    def generate_json(self, prompt: str) -> AIResponse:
        raise NotImplementedError

    def generate_text(self, prompt: str) -> AIResponse:
        raise NotImplementedError


class MockResearchAIClient(BaseResearchAIClient):
    provider_name = "mock"
    model_name = "mock-research"

    def generate_json(self, prompt: str) -> AIResponse:
        lowered = prompt.lower()
        if "trend objects" in lowered or "trend analyst" in lowered or "trends" in lowered:
            payload = {
                "trends": [
                    {
                        "title": "AI-assisted market validation",
                        "summary": "Founders increasingly use AI to accelerate research workflows.",
                        "opportunity": "Offer faster and cheaper research cycles.",
                        "risk": "Commodity tooling can compress margins.",
                        "category": "Productivity",
                    }
                ]
            }
        elif "direct_competitors" in lowered or "indirect_competitors" in lowered or "competitor research" in lowered:
            payload = {
                "direct_competitors": [
                    {
                        "name": "Example Direct Competitor",
                        "website": "https://example.com",
                        "description": "A sample direct competitor for local development.",
                        "pricing_model": "Subscription",
                        "target_audience": "Early-stage startups",
                    }
                ],
                "indirect_competitors": [
                    {
                        "name": "Example Adjacent Tool",
                        "website": "https://adjacent.example.com",
                        "description": "An adjacent product that can substitute the core use case.",
                        "pricing_model": "Freemium",
                        "target_audience": "Founders and operators",
                    }
                ],
            }
        elif "swot" in lowered:
            payload = {
                "strengths": ["Automated research at scale", "Clear reporting workflow"],
                "weaknesses": ["API dependency", "Need for data validation"],
                "opportunities": ["Niche vertical expansion", "Research subscriptions"],
                "threats": ["Search engine policy changes", "LLM cost inflation"],
            }
        else:
            payload = {
                "market_overview": "The market is competitive and evolving quickly.",
                "competitor_analysis": "Several direct and adjacent competitors are present.",
                "swot_summary": "The startup has meaningful upside with some execution risk.",
                "recommendations": "Validate a narrow niche and track competitor positioning.",
                "risk_assessment": "Primary risks are data quality, differentiation, and cost control.",
            }
        return AIResponse(provider=self.provider_name, model=self.model_name, payload=payload)

    def generate_text(self, prompt: str) -> AIResponse:
        return AIResponse(provider=self.provider_name, model=self.model_name, payload=prompt)


class OpenAIResearchAIClient(BaseResearchAIClient):
    provider_name = "openai"

    def __init__(self, model_name: str = "gpt-4o-mini") -> None:
        from openai import OpenAI

        self.model_name = model_name
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def generate_json(self, prompt: str) -> AIResponse:
        response = self.client.responses.create(model=self.model_name, input=prompt)
        text = response.output_text
        payload = json.loads(text)
        return AIResponse(provider=self.provider_name, model=self.model_name, payload=payload)

    def generate_text(self, prompt: str) -> AIResponse:
        response = self.client.responses.create(model=self.model_name, input=prompt)
        return AIResponse(provider=self.provider_name, model=self.model_name, payload=response.output_text)


class AnthropicResearchAIClient(BaseResearchAIClient):
    provider_name = "anthropic"

    def __init__(self, model_name: str = "claude-3-5-sonnet-latest") -> None:
        from anthropic import Anthropic

        self.model_name = model_name
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    def generate_json(self, prompt: str) -> AIResponse:
        message = self.client.messages.create(
            model=self.model_name,
            max_tokens=2048,
            messages=[{"role": "user", "content": prompt}],
        )
        text = message.content[0].text
        payload = json.loads(text)
        return AIResponse(provider=self.provider_name, model=self.model_name, payload=payload)

    def generate_text(self, prompt: str) -> AIResponse:
        message = self.client.messages.create(
            model=self.model_name,
            max_tokens=2048,
            messages=[{"role": "user", "content": prompt}],
        )
        return AIResponse(provider=self.provider_name, model=self.model_name, payload=message.content[0].text)


def get_ai_client() -> BaseResearchAIClient:
    provider = settings.AI_PROVIDER.lower()
    if provider == "openai" and settings.OPENAI_API_KEY:
        return OpenAIResearchAIClient()
    if provider == "claude" and settings.ANTHROPIC_API_KEY:
        return AnthropicResearchAIClient()
    return MockResearchAIClient()
