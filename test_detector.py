from detector import analyse


def test_kyc_scam_is_high():
    msg = "Your account will be blocked today. Update KYC immediately: http://bit.ly/x1"
    assert analyse(msg)["level"] == "High"


def test_otp_request_is_flagged():
    assert analyse("Please share the OTP to get your refund")["score"] >= 45


def test_safety_notice_is_not_flagged():
    assert analyse("123456 is your OTP. Do not share your OTP with anyone.")["level"] == "Low"


def test_normal_message_is_low():
    assert analyse("Are we meeting for lunch at 1?")["score"] == 0
