import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com/"
response = requests.get(url)
print(response.status_code)   # should print 200
soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify()[:500]) # preview HTML
quotes = []
authors = []

for quote in soup.find_all("span", class_="text"):
    quotes.append(quote.get_text())

for author in soup.find_all("small", class_="author"):
    authors.append(author.get_text())

print(quotes[:5], authors[:5])
import pandas as pd

df = pd.DataFrame({"Quote": quotes, "Author": authors})
df.to_csv("d:/Project/quotes_dataset.csv", index=False)
print("Dataset saved as quotes_dataset.csv")
import pandas as pd

df = pd.read_csv("d:/Project/quotes_dataset.csv")
print(df.head())   # shows first 5 rows
import os
print("Current working directory:", os.getcwd())
