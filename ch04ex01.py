import requests
from bs4 import BeautifulSoup


url = "https://books.toscrape.com/"
response = requests.get(url)
response.raise_for_status()

html = response.text

soup = BeautifulSoup(html, "html.parser")
items = soup.select("ol.row > li")

