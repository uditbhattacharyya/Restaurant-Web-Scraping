import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

# Scrape first 5 pages
for page in range(1, 6):

    if page == 1:
        url = "https://books.toscrape.com/"
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        name = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.p["class"][1]

        data.append({
            "Book Name": name,
            "Price": price,
            "Rating": rating
        })

    print(f"Page {page} scraped successfully")

# Create DataFrame
df = pd.DataFrame(data)

# Save data to CSV
df.to_csv("books_data.csv", index=False, encoding="utf-8-sig")

print("\nScraping completed successfully!")
print(f"Total books collected: {len(df)}")
print("\nFirst 5 records:")
print(df.head())