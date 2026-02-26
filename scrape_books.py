# import requests
# from bs4 import BeautifulSoup
# import json
#
# BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
#
# all_books = []
#
# print("Scraping started...")
#
# for page in range(1, 51):  # 50 pages → 1000 books
#     url = BASE_URL.format(page)
#     print("Scraping page:", page)
#
#     r = requests.get(url)
#     soup = BeautifulSoup(r.text, "html.parser")
#
#     books = soup.select("article.product_pod")
#
#     for book in books:
#         title = book.h3.a["title"]
#         price = book.select_one(".price_color").text
#         availability = book.select_one(".instock.availability").text.strip()
#
#         all_books.append({
#             "title": title,
#             "price": price,
#             "availability": availability
#         })
#
# # Save JSON
# with open("books_data.json", "w", encoding="utf-8") as f:
#     json.dump(all_books, f, indent=4, ensure_ascii=False)
#
# print("Scraping completed!")
# print("Total books scraped:", len(all_books))
# print("Saved as books_data.json")


import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

all_books = []

print("Scraping started...")

for page in range(1, 51):  # 50 pages → 1000 books
    url = BASE_URL.format(page)
    print("Scraping page:", page)

    r = requests.get(url)
    r.encoding = "utf-8"            # CRITICAL FIX
    soup = BeautifulSoup(r.text, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:
        title = book.h3.a["title"]

        # ✅ FIX: Extract symbol correctly
        price = book.select_one(".price_color").text.strip()

        availability = (
            book.select_one(".instock.availability")
            .text.strip()
            .replace("\n", "")
        )

        all_books.append({
            "title": title,
            "price": price,
            "availability": availability
        })

# Save JSON
with open("books_data.json", "w", encoding="utf-8") as f:
    json.dump(all_books, f, indent=4, ensure_ascii=False)

print("Scraping completed!")
print("Total books scraped:", len(all_books))
print("Saved as books_data.json")
