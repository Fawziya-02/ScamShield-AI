# Step 1: Create risk scoring function

def calculate_risk(spam_probability, warnings, sensitive_request=False):

    # Step 2: Calculate machine learning score

    ml_score = spam_probability * 70


    # Step 3: Assign points to warning categories

    pattern_weights = {

        "Prize or Reward": 10,

        "Urgent Action": 15,

        "Money or Payment": 15,

        "Personal Information": 30
    }


    # Step 4: Calculate pattern score

    pattern_score = 0

    for warning in warnings:

        pattern_score += pattern_weights.get(warning, 0)


    # Step 5: Limit pattern score

    pattern_score = min(pattern_score, 30)


    # Step 6: Calculate total risk score

    risk_score = round(ml_score + pattern_score)


    # Step 7: Stronger warning for sensitive requests

    if sensitive_request:

        risk_score = max(risk_score, 70)


    # Step 8: Keep risk score within 100

    risk_score = min(risk_score, 100)


    # Step 9: Decide risk level

    if risk_score < 30:

        risk_level = "LOW"

    elif risk_score < 60:

        risk_level = "MEDIUM"

    else:

        risk_level = "HIGH"


    return risk_score, risk_level