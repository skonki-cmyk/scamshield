import csv

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from detector import analyse

ADVICE = {
    "High": "Do not click, reply or pay. Contact the organisation using its official number.",
    "Medium": "Verify through an official website or phone number before doing anything.",
    "Low": "No strong warning signs found. This does not guarantee the message is safe.",
}


@st.cache_resource
def load_model():
    with open("messages.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    model.fit([r["message"] for r in rows], [r["label"].strip().lower() for r in rows])
    return model


st.set_page_config(page_title="ScamShield", page_icon="🛡️")
st.title("🛡️ ScamShield")
st.write("Paste a suspicious message to check it for signs of fraud.")

message = st.text_area("Message", height=180)

if st.button("Check message", type="primary"):
    if not message.strip():
        st.info("Paste a message first.")
    else:
        result = analyse(message)
        level = result["level"]
        model_says_scam = load_model().predict([message])[0] == "scam"
        if model_says_scam and level == "Low":
            level = "Medium"
        show = {"High": st.error, "Medium": st.warning, "Low": st.success}[level]
        show(f"{level} risk")
        for item in result["signs"]:
            st.text(f"• {item['sign']}: “{item['found']}”")
        if model_says_scam:
            st.text("• The ML model finds this similar to scam messages")
        st.write(ADVICE[level])

st.caption("Lost money? In India, call 1930 or report at cybercrime.gov.in.")
