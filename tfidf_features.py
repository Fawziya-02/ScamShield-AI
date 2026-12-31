import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from preprocessing import preprocess_text

data = pd.read_csv("data/sample_messages.csv")

data["cleaned_message"] = data["message"].apply(preprocess_text)

vectorizer = TfidfVectorizer()

features = vectorizer.fit_transform(data["cleaned_message"])

print("Feature names:")
print(vectorizer.get_feature_names_out())

print("TF-IDF values:")
print(features.toarray())