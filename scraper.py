import requests
from bs4 import BeautifulSoup
from config import WEBSITE_URL, HEADERS

def scrape_data():
    response = requests.get(WEBSITE_URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    items = []

    cards = soup.select(".product_pod")

    for card in cards:
        title = card.h3.a["title"]
        price = card.select_one(".price_color").text

        items.append({
            "title": title,
            "price": price
        })

    return items