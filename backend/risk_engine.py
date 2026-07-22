def calculate_risk(helmet_missing, vest_missing, mask_missing, machinery):
    score = (
        helmet_missing * 30
        + vest_missing * 25
        + mask_missing * 15
        + machinery * 10
    )

    if score >= 70:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return score, level