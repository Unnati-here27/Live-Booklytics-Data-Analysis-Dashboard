import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
from database import create_table, save_books

base_url = "https://books.toscrape.com/"
current_url = base_url

all_books = []
page_count = 0
max_pages =10

while current_url and page_count < max_pages:

    print("Scraping:", current_url)

    response = requests.get(
        current_url,
        timeout=15,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:

        title = book.select_one("h3 a")["title"]

        price_text = book.select_one(".price_color").get_text(strip=True)
        price = float(price_text.replace("£", "").replace("Â", ""))

        availability = book.select_one(
            ".availability"
        ).get_text(strip=True)

        rating_class = book.select_one(".star-rating")["class"]
        rating = rating_class[1]

        all_books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability
        })

    page_count += 1

    # Find the next page
    next_button = soup.select_one("li.next a")

    if next_button:
        current_url = urljoin(current_url, next_button["href"])
    else:
        current_url = None

    # Small delay between requests
    if current_url:
        time.sleep(1)

print("\nScraping completed!")
print("Pages scraped:", page_count)
print("Total books collected:", len(all_books))
create_table()
save_books(all_books)

for book in all_books:
    print("-------------------------")
    print("Title:", book["title"])
    print("Price: £", book["price"])
    print("Rating:", book["rating"])
    print("Availability:", book["availability"])