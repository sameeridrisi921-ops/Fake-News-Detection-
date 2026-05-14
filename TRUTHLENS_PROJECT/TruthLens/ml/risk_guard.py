from ..config import UNCERTAIN_IF_BELOW, RISK_FLAG_IF_BELOW

def apply_risk_policy(raw_label: str, confidence: float):
    raw_label = (raw_label or "").lower().strip()
    conf = float(confidence)

    # risk banner
    risk_flag = 1 if conf < RISK_FLAG_IF_BELOW else 0

    # safety downgrade
    if conf < UNCERTAIN_IF_BELOW:
        return "uncertain", 1

    if raw_label not in ("real", "fake"):
        return "uncertain", 1

    return raw_label, risk_flag
