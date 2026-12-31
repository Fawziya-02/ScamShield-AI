# ScamShield-AI

### SMS Spam Detection and Risk Assessment System

ScamShield-AI is a machine learning application designed to identify spam messages and highlight potential security risks in SMS text.

The project combines machine learning with rule-based detection to provide message classification, suspicious pattern warnings, and a risk score.

## Project Overview

SMS spam messages may contain misleading prize claims, urgent requests, or attempts to obtain sensitive information.

ScamShield-AI analyzes message text and provides:

- Spam or ham classification
- Suspicious pattern detection
- Sensitive information request warnings
- Risk score from 0 to 100
- Risk level: Low, Medium, or High
- Interactive web interface

## Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Joblib
- Regular Expressions (Regex)
- Streamlit
- Git and GitHub

## Dataset

The project uses the SMS Spam Collection dataset from the UCI Machine Learning Repository.

- Total messages: 5,574
- Training messages: 4,459
- Testing messages: 1,115

The dataset contains two categories:

- Ham: Legitimate SMS messages
- Spam: Unwanted SMS messages

Dataset source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

The dataset is not included in this repository.

## Machine Learning Process

1. Load the SMS dataset.
2. Separate messages and labels.
3. Split the dataset into training and testing sets.
4. Convert text into numerical features using TF-IDF.
5. Train Naive Bayes and Logistic Regression models.
6. Evaluate their performance.
7. Compare the results.
8. Save the selected Logistic Regression pipeline using Joblib.

## Model Performance

Both models were evaluated using the same testing dataset.

| Metric | Naive Bayes | Logistic Regression |
|---|---|---|
| Accuracy | 96.23% | 97.49% |
| Spam Precision | 100% | 100% |
| Spam Recall | 72% | 81% |
| Spam F1-score | 84% | 90% |

Logistic Regression was selected because it achieved higher accuracy, spam recall, and spam F1-score on the testing dataset.

## Suspicious Pattern Detection

The application checks messages for predefined warning categories:

- Prize or Reward
- Urgent Action
- Personal Information
- Money or Payment

It also checks for possible requests involving OTPs, passwords, or PINs.

These checks are based on manually written rules.

## Risk Scoring

The application combines the machine learning model's spam probability estimate with predefined warning categories.

The result is a custom score between 0 and 100.

Risk levels:

- Low: Below 30
- Medium: 30 to 59
- High: 60 and above

Sensitive-information request rules may increase the risk score.

The risk score is not a verified probability of fraud.

## Web Application

The user can:

1. Open the Streamlit application.
2. Enter or paste an SMS message.
3. Click Analyze Message.
4. View the final message classification.
5. Review the risk score and detected warning signs.

The final classification combines the machine learning prediction with selected security rules.

## Installation

Clone the repository:

```bash
git clone https://github.com/Fawziya-02/ScamShield-AI.git
```

Open the project directory:

```bash
cd ScamShield-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## Project Files

- `app.py`: Streamlit web application
- `train_model.py`: Model training and evaluation
- `suspicious_patterns.py`: Suspicious pattern detection
- `risk_scoring.py`: Risk score calculation
- `test_model.py`: Local prediction testing
- `scamshield_model.pkl`: Saved machine learning pipeline
- `requirements.txt`: Required Python libraries

## Limitations

- The machine learning model can make incorrect predictions.
- Suspicious pattern rules may produce false warnings.
- Some spam messages may not be detected.
- A ham prediction does not guarantee that a message is safe.
- Risk scores are custom warning estimates, not verified fraud probabilities.

## Future Improvements

- Improve spam detection recall.
- Test additional machine learning models.
- Improve sensitive-request detection.
- Reduce false-positive warnings.
- Evaluate risk scoring on more messages.
- Improve the user interface.

## Developer

Developed by Fawziya.

GitHub: https://github.com/Fawziya-02

## Disclaimer

ScamShield-AI is an educational SMS spam detection project.

Its predictions should not be treated as proof that a message is safe or fraudulent.