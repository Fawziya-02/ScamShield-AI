import joblib

from suspicious_patterns import detect_suspicious_patterns
from risk_scoring import calculate_risk


# Step 1: Load saved model

model = joblib.load("scamshield_model.pkl")


# Step 2: Get SMS from user

message = input("Enter an SMS message: ")


# Step 3: Predict spam or ham

prediction = model.predict([message])[0]


# Step 4: Get spam probability

probabilities = model.predict_proba([message])[0]

spam_index = list(model.classes_).index("spam")

spam_probability = probabilities[spam_index]


# Step 5: Detect suspicious patterns

warnings = detect_suspicious_patterns(message)


# Step 6: Calculate risk score

risk_score, risk_level = calculate_risk(
    spam_probability,
    warnings
)


# Step 7: Display results

print("\n========== SCAMSHIELD-AI ==========")

print("\nMessage:", message)

print("\nPrediction:", prediction.upper())

print("\nRisk Score:", risk_score, "/100")

print("Risk Level:", risk_level)

print("\nSuspicious Patterns:")

if warnings:
    for warning in warnings:
        print("-", warning)
else:
    print("No suspicious patterns detected.")