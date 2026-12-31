# Step 1: Import Regex

import re


# Step 2: Create suspicious pattern categories

suspicious_patterns = {

    "Prize or Reward": [
        "prize",
        "winner",
        "reward",
        "congratulations"
    ],

    "Urgent Action": [
        "urgent",
        "immediately",
        "act now"
    ],

    "Personal Information": [
        "password",
        "otp",
        "pin"
    ],

    "Money or Payment": [
        "payment",
        "transfer money",
        "bank account"
    ]
}


# Step 3: Detect suspicious categories

def detect_suspicious_patterns(message):

    message = message.lower()

    detected_categories = []

    for category, words in suspicious_patterns.items():

        for word in words:

            pattern = r"\b" + re.escape(word) + r"\b"

            if re.search(pattern, message):

                detected_categories.append(category)

                break

    return detected_categories


# Step 4: Detect requests for sensitive information

def detect_sensitive_request(message):

    message = message.lower()

    # Step 5: Store safety advice phrases

    safe_phrases = [
        "never share",
        "do not share",
        "don't share",
        "never give",
        "do not give",
        "don't give"
    ]

    # Step 6: Check for safety advice

    for phrase in safe_phrases:

        if phrase in message:

            return False

    # Step 7: Store request words

    request_words = [
        "share",
        "send",
        "provide",
        "enter",
        "give"
    ]

    # Step 8: Store sensitive words

    sensitive_words = [
        "otp",
        "password",
        "pin"
    ]

    # Step 9: Check for sensitive requests

    for request in request_words:

        for sensitive in sensitive_words:

            pattern = (
                r"\b" + re.escape(request) +
                r"\b.{0,40}\b" +
                re.escape(sensitive) + r"\b"
            )

            if re.search(pattern, message):

                return True

    return False