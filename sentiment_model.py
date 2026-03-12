from transformers import pipeline
import pandas as pd

# Load model explicitly
classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

# Load dataset
data = pd.read_csv("dataset.csv")

print("\nAmazon Product Review Sentiment Analysis\n")

for index, row in data.iterrows():

    review = row["text"]

    result = classifier(review)[0]

    label = result["label"]
    score = result["score"]

    prediction = "Positive" if label == "POSITIVE" else "Negative"

    print("Text:", review)
    print("Prediction:", prediction)
    print("Confidence:", round(score,2))
    print("-------------------------------------")