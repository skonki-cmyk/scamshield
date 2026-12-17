import streamlit as st

from detector import analyse

ADVICE = {
    "High": "Do not click, reply or pay. Contact the organisation using its official number.",
    "Medium": "Verify through an official website or phone number before doing anything.",
    "Low": "No strong warning signs found. This does not guarantee the message is safe.",
}

st.set_page_config(page_title="ScamShield", page_icon="🛡️")
st.title("🛡️ ScamShield")
st.write("Paste a suspicious message to check it for signs of fraud.")

message = st.text_area("Message", height=180)

if st.button("Check message", type="primary"):
    if not message.strip():
        st.info("Paste a message first.")
    else:
        result = analyse(message)
        show = {"High": st.error, "Medium": st.warning, "Low": st.success}[result["level"]]
        show(f"{result['level']} risk (score {result['score']}/100)")
        for item in result["signs"]:
            st.text(f"• {item['sign']}: “{item['found']}”")
        st.write(ADVICE[result["level"]])

st.caption("Lost money? In India, call 1930 or report at cybercrime.gov.in.")
