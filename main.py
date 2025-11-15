import requests
from bs4 import BeautifulSoup

URL = "https://appbrewery.github.io/instant_pot/"

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

price = float(f"{soup.find(class_="a-price-whole").text}{soup.find(class_="a-price-fraction").text}")
