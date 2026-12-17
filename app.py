import csv

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from detector import analyse

STEPS = {
    "High": ["Do not click, reply or pay.", "Block the sender.",
             "Contact the organisation on its official number."],
    "Medium": ["Do not act yet.", "Verify through an official website or number."],
    "Low": ["No strong warning signs, but stay careful.", "Never share an OTP or PIN."],
}
EXAMPLES = {
    "KYC alert": "Your account will be blocked today. Update KYC immediately: http://bit.ly/x1",
    "Prize": "You won a lottery! Pay Rs 500 processing fee.",
    "Friendly chat": "Are we meeting for lunch at 1?",
}


@st.cache_resource
def load_model():
    with open("messages.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    model = make_pipeline(TfidfVectorizer(), LogisticRegression())
    model.fit([r["message"] for r in rows], [r["label"].strip().lower() for r in rows])
    return model


def fill(text):
    st.session_state.message = text


st.set_page_config(page_title="ScamShield", page_icon="🛡️")
st.title("🛡️ ScamShield")
st.subheader("Check a message before you trust it")

st.caption("Try an example")
for column, (name, text) in zip(st.columns(3), EXAMPLES.items()):
    column.button(name, on_click=fill, args=(text,), use_container_width=True)

message = st.text_area("Message", key="message", height=160,
                       placeholder="Paste an SMS, WhatsApp or email message here")

if st.button("Check message", type="primary", use_container_width=True):
    if not message.strip():
        st.info("Paste a message first.")
    else:
        result = analyse(message)
        level = result["level"]
        model_says_scam = load_model().predict([message])[0] == "scam"
        if model_says_scam and level == "Low":
            level = "Medium"

        show = {"High": st.error, "Medium": st.warning, "Low": st.success}[level]
        show(f"### {level} risk")

        signs = [f"{s['sign']}: “{s['found']}”" for s in result["signs"]]
        if model_says_scam:
            signs.append("The ML model finds this similar to scam messages")

        left, right = st.columns(2)
        with left.container(border=True):
            st.markdown("**Warning signs**")
            for sign in signs or ["None found"]:
                st.text(f"• {sign}")
        with right.container(border=True):
            st.markdown("**What to do**")
            for step in STEPS[level]:
                st.text(f"• {step}")

st.divider()
st.caption("Lost money? In India, call 1930 or report at cybercrime.gov.in.")