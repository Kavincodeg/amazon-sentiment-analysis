# Amazon Product Review Sentiment Analysis

This project performs sentiment analysis on Amazon product reviews using a pre-trained Transformer model from Hugging Face.

## Model Used

DistilBERT (distilbert-base-uncased-finetuned-sst-2-english)

## Libraries Used

* Python
* Transformers
* Pandas
* PyTorch

## Project Structure

amazon_sentiment_project
│
├── dataset.csv
├── sentiment_model.py
└── requirements.txt

## How It Works

1. The dataset of Amazon reviews is loaded using Pandas.
2. A pre-trained DistilBERT sentiment analysis model is loaded using Hugging Face Transformers.
3. Each review is analyzed by the model.
4. The model predicts whether the sentiment is **Positive** or **Negative** along with a confidence score.

## Example Output

Text: Great product
Prediction: Positive
Confidence: 1.0

## Run the Project

Install dependencies:

pip install -r requirements.txt

Run the program:

python sentiment_model.py
