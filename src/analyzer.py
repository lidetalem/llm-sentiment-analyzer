"""LLM-based sentiment classification with JSON validation."""
import json
import os
from typing import Any
from openai import OpenAI


class SentimentAnalyzer:
    """Classify text and return a validated sentiment result."""
    LABELS = {"positive", "negative", "neutral"}

    def __init__(self, api_key: str | None = None, model: str | None = None, client: Any | None = None):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        if client is not None:
            self.client = client
        else:
            key = api_key or os.getenv("OPENAI_API_KEY")
            if not key:
                raise ValueError("OPENAI_API_KEY is missing. Add it to .env or pass api_key.")
            self.client = OpenAI(api_key=key)

    def analyze(self, text: str) -> dict[str, str | float]:
        """Return sentiment, confidence estimate, and explanation."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text cannot be empty.")
        response = self.client.chat.completions.create(
            model=self.model,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": 'Analyze sentiment. Return JSON with "sentiment" (positive, negative, or neutral), "confidence" (number from 0 to 1), and "explanation" (brief string). Confidence is an estimate, not a calibrated probability.'},
                {"role": "user", "content": text.strip()},
            ],
        )
        raw = response.choices[0].message.content
        try:
            data = json.loads(raw or "")
            sentiment = str(data["sentiment"]).lower()
            confidence = float(data["confidence"])
            explanation = str(data["explanation"]).strip()
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as error:
            raise RuntimeError("The model returned an invalid sentiment result.") from error
        if sentiment not in self.LABELS or not 0 <= confidence <= 1 or not explanation:
            raise RuntimeError("The model returned a sentiment result outside the expected format.")
        return {"sentiment": sentiment, "confidence": confidence, "explanation": explanation}
