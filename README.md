# LLM Sentiment Analyzer

A Python text-analysis tool that classifies a message as positive, negative, or neutral and provides a short explanation. It uses an LLM to consider context instead of relying only on a list of keywords.

## Features
- Positive, negative, or neutral classification
- Short explanation for the result
- Model-estimated confidence score
- JSON output validation
- Tests that do not make live API requests

## Setup
```bash
git clone https://github.com/lidetalem/llm-sentiment-analyzer.git
cd llm-sentiment-analyzer
python -m venv .venv
```
Activate with `.venv\Scripts\Activate.ps1` on Windows PowerShell or `source .venv/bin/activate` on macOS/Linux, then run:
```bash
python -m pip install -r requirements.txt
```
Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`) and add your OpenAI API key. The model defaults to `gpt-4o-mini`.

## Example
```python
from dotenv import load_dotenv
from src.analyzer import SentimentAnalyzer

load_dotenv()
result = SentimentAnalyzer().analyze(
    "The support team was kind and solved my issue quickly."
)
print(result)
```
Example result:
```json
{
  "sentiment": "positive",
  "confidence": 0.94,
  "explanation": "The writer is satisfied with the helpful and quick support."
}
```
Confidence is an estimate from the model, not a statistically calibrated probability.

## Tests
Run `python -m pytest`. Tests use a fake client and do not need an API key.

## Project structure
- `src/analyzer.py` — classification and output validation
- `examples/review_analysis.py` — sample review analysis
- `tests/test_analyzer.py` — unit tests

## Notes
Sarcasm, mixed opinions, dialect, and cultural context can make sentiment difficult to classify. Do not use this tool as the sole basis for important decisions. Live use requires an OpenAI API key and may incur charges.

## License
MIT. See [LICENSE](LICENSE).
