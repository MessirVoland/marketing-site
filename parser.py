#import subprocess, sys
#subprocess.check_call([sys.executable, "-m", "pip", "install", "beautifulsoup4", "requests"])

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv
import time


srap_books = []
URL = "https://books.toscrape.com/"

while URL:
    print("Обрабатываем: ", URL)
    response = requests.get(
        URL,
        headers={"User-Agent": "PythonLearningParser/1.0"},
        timeout=15
        )


    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")
    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text
        availbility = book.select_one(".availability").text.strip()
        rating = book.select_one("p.star-rating")["class"][1]
        link = urljoin(URL, book.h3.a["href"])
        """
        print("Название: ", title)
        print("Цена: ", price)
        print("Рейтинг: ", rating)
        print("Ссылка: ", link) 
        print("Наличие: ", availbility)
        print("-" * 40)
        """
        srap_books.append({
            "title" : title,
            "price" : price,
            "rating" : rating,
            "link" : link,
            "availbility" : availbility
            })

    next_button = soup.select_one("li.next a")

    if next_button:
        URL = urljoin(URL, next_button["href"])
    else:
        URL = ""

    #time.sleep(1)

with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["title", "price", "rating", "link", "availbility"]
        )
    writer.writeheader()
    writer.writerows(srap_books)

print("Собрано книг: ", len(books))
print("Данные сохранены")

        
