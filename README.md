# ScamShield
Checks a message for common signs of online fraud.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Test
    python -m pytest

## How it works
`detector.py` holds the rules and scoring. `app.py` is the web page.
English only, rule-based. It can miss scams and can flag genuine messages.

## Next steps
1. Collect labelled messages and measure the rules' accuracy.
2. Add an ML model (scikit-learn) and compare it with the rules.
3. Screenshot upload (OCR), Telugu and Hindi.
4. FastAPI, PostgreSQL and community reports.
