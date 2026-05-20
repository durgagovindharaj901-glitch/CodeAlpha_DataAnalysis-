reviews = [
    "I love this product, it works great!",
    "Terrible experience, I will never buy again.",
    "It’s okay, not the best but not the worst.",
    "Absolutely fantastic quality and fast delivery!",
    "The item broke after one use, very disappointed."
]
from textblob import TextBlob

sentiments = []
for review in reviews:
    blob = TextBlob(review)
    polarity = blob.sentiment.polarity   # -1 negative, +1 positive
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    sentiments.append((review, sentiment))

for r, s in sentiments:
    print(f"{r} --> {s}")
import pandas as pd

df = pd.DataFrame(sentiments, columns=["Review", "Sentiment"])
df.to_csv("d:/Project/sentiment_dataset.csv", index=False)
print("Sentiment dataset saved as sentiment_dataset.csv")
df_loaded = pd.read_csv("d:/Project/sentiment_dataset.csv")
print(df_loaded.head())   # shows first 5 rows of the loaded dataset