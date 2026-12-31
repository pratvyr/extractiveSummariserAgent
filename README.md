# Extractive Summariser Agent

TextRank-style extractive summarisation: sentence similarity graph plus PageRank, keeping original order. Mock LLM not needed.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "summary": "Battery life improves when deep sleep dominates the duty cycle. Deep sleep plus a modest battery is the practical sweet spot.",
  "sentences_in": 6,
  "sentences_out": 2,
  "compression": 0.333,
  "audit": [
    "extractive only: no sentences invented"
  ]
}
```

## Files

- `extractive_summariser_agent.py` — core logic
- `main.py` — CLI
- `sample_text.txt` — sample input
- `tests/test_extractive_summariser_agent.py` — unit tests (7 passing)
- `REPORT.md` — build report
