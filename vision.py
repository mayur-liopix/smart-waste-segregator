import random

LABELS = ["ORGANIC", "PLASTIC", "PAPER", "METAL", "OTHER"]

CONF_THRESHOLD = 0.70
HIGH_MOISTURE = 600   # placeholder: EEE will give the real calibrated value


def decide(label, conf, moisture_raw, probe_reliable=False):
    """Apply the page 8 rules in order. Returns (destination, reason)."""
    if label == "OTHER" or conf < CONF_THRESHOLD:
        return "REJECT", "Low confidence or OTHER"
    if label == "ORGANIC":
        return "WET", "Organic predicted"
    if label == "METAL":
        return "METAL", "Metal predicted (high conductivity is expected)"
    if label in ("PLASTIC", "PAPER"):
        if probe_reliable and moisture_raw > HIGH_MOISTURE:
            return "REJECT", "Possible contamination"
        return label, "Camera prediction"
    return "REJECT", "Unknown label"


def classify(moisture_raw):
    """FAKE version for now. Returns random answers in the final format."""
    label = random.choice(LABELS)
    conf = round(random.uniform(0.5, 1.0), 2)
    destination, reason = decide(label, conf, moisture_raw)
    return {
        "label": label,
        "confidence": conf,
        "destination": destination,
        "reason": "MOCK: " + reason,
    }


if __name__ == "__main__":
    print(classify(420))