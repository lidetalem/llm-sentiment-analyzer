"""Tests for sentiment classification."""
from types import SimpleNamespace
import pytest
from src.analyzer import SentimentAnalyzer

class FakeClient:
    def __init__(self, content='{"sentiment":"positive","confidence":0.9,"explanation":"The review is complimentary."}'):
        self.content = content
        self.chat = SimpleNamespace(completions=self)
    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=self.content))])

def test_analyze_returns_valid_result():
    result = SentimentAnalyzer(client=FakeClient()).analyze("I really enjoyed this.")
    assert result["sentiment"] == "positive"
    assert result["confidence"] == 0.9

def test_empty_text_is_rejected():
    with pytest.raises(ValueError, match="Text cannot be empty"):
        SentimentAnalyzer(client=FakeClient()).analyze("")

def test_invalid_model_json_is_rejected():
    with pytest.raises(RuntimeError, match="invalid sentiment result"):
        SentimentAnalyzer(client=FakeClient("not json")).analyze("Mixed feelings.")
