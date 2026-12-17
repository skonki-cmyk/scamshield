"""Rule-based scam checks. Each rule adds points; the total gives the risk level."""
import re

# (warning sign shown to the user, points, pattern)
RULES = [
    ("Asks for an OTP, PIN, CVV or password", 45,
     r"\b(share|send|enter|tell|provide|confirm)\b[^.!?\n]{0,30}\b(otp|pin|cvv|password)\b"),
    ("Threatens arrest or legal action", 40,
     r"\b(digital arrest|arrest warrant|you will be arrested|legal action against you)\b"),
    ("Pressures you to act urgently", 20,
     r"\b(urgent(ly)?|immediately|within \d+ (hours?|minutes?)|expires? today|last chance)\b"),
    ("Says your account or service will be blocked", 25,
     r"\b(blocked|suspended|deactivated|disconnected)\b"),
    ("Mentions a KYC or PAN update", 20,
     r"\b(kyc|pan (card )?(update|verification))\b"),
    ("Promises a prize or easy money", 30,
     r"\b(lottery|you (have )?won|cash prize|work from home|earn (rs\.?|inr|₹)\s?\d+)"),
    ("Asks for a fee or payment", 25,
     r"\b(registration fee|processing fee|refundable deposit|pay (rs\.?|inr|₹)\s?\d+)"),
    ("Contains a shortened link or an app file", 35,
     r"(bit\.ly/|tinyurl\.com/|cutt\.ly/|\.apk\b)"),
    ("Contains a link", 10, r"(https?://|www\.)\S+"),
    ("Claims police or a parcel problem", 50,
     r"\b(parcel has drugs|police are coming|stay on (the )?video call)\b"),    ("Someone on a new number asks for money", 35,
     r"\bnew number\b.{0,80}\b(money|send|upi)\b"),
    ("Asks you to return money sent by mistake", 35,
     r"\bby mistake\b.{0,60}\b(return|send it back|refund)\b"),]

# "Never share your OTP" is a safety notice, not a request.
SAFE_NOTICE = re.compile(
    r"\b(do not|don't|never)\s+(share|send|enter|tell|provide)\b[^.!?\n]*", re.I)


def analyse(message: str) -> dict:
    text = SAFE_NOTICE.sub(" ", message.replace("’", "'"))
    signs, score = [], 0
    for label, points, pattern in RULES:
        match = re.search(pattern, text, re.I)
        if match:
            signs.append({"sign": label, "found": match.group(0)})
            score += points
    score = min(score, 100)
    level = "High" if score >= 50 else "Medium" if score >= 25 else "Low"
    return {"score": score, "level": level, "signs": signs}
