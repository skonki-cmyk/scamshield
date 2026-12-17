# ScamShield
Checks a message for signs of online fraud, using hand-written rules and an ML model.

**Live demo:** https://scamshield-33yesfnwetbpbzxs2t3lwx.streamlit.app/

## Run
    pip install -r requirements.txt
    streamlit run app.py

## How it works
- Rules (`detector.py`) flag OTP requests, threats, fees and suspicious links.
- A TF-IDF and logistic regression model raises "Low" results to "Medium" if they look like scams.

## Results on 20 test messages (synthetic)
| Approach | Scams caught | Safe wrongly flagged |
|---|---|---|
| Rules | 1/10 | 1/10 |
| ML model | 7/10 | 1/10 |

## Limitations
English only. The data is made up and small, so real-world accuracy is unknown.
