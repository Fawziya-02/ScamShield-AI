import pandas as pd
from preprocessing import preprocess_text

data = pd.read_csv("data/sample_messages.csv")

data["cleaned_message"] = data["message"].apply(preprocess_text)

print(data[["message", "cleaned_message"]])