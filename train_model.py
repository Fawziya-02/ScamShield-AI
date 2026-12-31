# Step 1: Import required libraries
import joblib
import csv
import pandas as pd
from suspicious_patterns import detect_suspicious_patterns
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Step 1: Load our dataset

data = pd.read_csv(
    "data/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"],
    encoding="latin-1",
    quoting=csv.QUOTE_NONE
)

print("Total messages:", len(data))


# Step 2: Separate inputs and labels

X = data["message"]
y = data["label"]


# Step 3: Split training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training messages:", len(X_train))
print("Testing messages:", len(X_test))


# Step 4: Create Naive Bayes pipeline

naive_bayes_model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])


# Step 5: Create Logistic Regression pipeline

logistic_model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])


# Step 6: Train both models

naive_bayes_model.fit(X_train, y_train)

print("\nNaive Bayes model trained successfully!")

logistic_model.fit(X_train, y_train)
joblib.dump(logistic_model, "scamshield_model.pkl")
print("Logistic Regression model trained successfully!")


# Step 7: Make predictions

nb_predictions = naive_bayes_model.predict(X_test)

logistic_predictions = logistic_model.predict(X_test)


# Step 8: Evaluate Naive Bayes

nb_accuracy = accuracy_score(y_test, nb_predictions)

print("\n========== NAIVE BAYES ==========")

print("Accuracy:", nb_accuracy)

print("\nClassification Report:")

print(classification_report(y_test, nb_predictions))


# Step 9: Evaluate Logistic Regression

logistic_accuracy = accuracy_score(y_test, logistic_predictions)

print("\n========== LOGISTIC REGRESSION ==========")

print("Accuracy:", logistic_accuracy)

print("\nClassification Report:")

print(classification_report(y_test, logistic_predictions))


# Step 10: Compare both models

print("\n========== MODEL COMPARISON ==========")

print("Naive Bayes Accuracy:", nb_accuracy)

print("Logistic Regression Accuracy:", logistic_accuracy)


# Step 11: Find the model with higher accuracy

if nb_accuracy > logistic_accuracy:
    print("\nNaive Bayes has higher accuracy!")

elif logistic_accuracy > nb_accuracy:
    print("\nLogistic Regression has higher accuracy!")

else:
    print("\nBoth models have the same accuracy!")
# Step 12: Test ScamShield-AI

message = input("\nEnter an SMS message: ")

prediction = logistic_model.predict([message])[0]

warnings = detect_suspicious_patterns(message)

print("\n========== SCAMSHIELD-AI ==========")

print("\nMessage:", message)

print("\nPrediction:", prediction.upper())

print("\nSuspicious Patterns:")

if warnings:

    for warning in warnings:

        print("-", warning)

else:

    print("No suspicious patterns detected.")