"""Analyze a sample product review."""
from dotenv import load_dotenv
from src.analyzer import SentimentAnalyzer

load_dotenv()
review = "The delivery was faster than expected and the product works perfectly."
print(SentimentAnalyzer().analyze(review))
