import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com"
response = requests.get(url, timeout=30)
response.raise_for_status()

html = response.text

soup = BeautifulSoup(html, "html.parser")

# 검색 할 웹페이지에서 선택
items = soup.select("article.product_pod")

rows = []
BASE_URL = url
for item in items:
    a_tag = item.select_one("h3 a")
    title = a_tag["title"]
    
    relative_url = a_tag["title"]
    detail_url = BASE_URL + relative_url
    print(detail_url)
    
    price = item.select_one("p.price_color").get_text(strip=True)
    availability = item.select_one("p.instock.availability").get_text(" ", strip=True)
    
    rating_tag = item.select_one("p.star-rating")
    rating = rating_tag["class"][1] 
    
    rows.append({
        "title": title,
        "price": price,
        "availability": availability,
        "rating": rating,
        "detail_url": detail_url
    })
    
print(rows)