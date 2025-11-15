import requests
from bs4 import BeautifulSoup
import smtplib
import os

from dotenv import load_dotenv

load_dotenv()
MY_EMAIL =os.getenv("MY_EMAIL")
PASSWORD = os.getenv("PASSWORD")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")

URL = "https://www.amazon.com/Chalkovsky-Premium-Edible-Chalk-Impurities/dp/B08W9PXT88/ref=pd_ci_mcx_mh_mcx_views_0_image?pd_rd_w=HbZ8K&content-id=amzn1.sym.679481c3-2bf4-4843-80c0-ffb319282e84%3Aamzn1.symc.c3d5766d-b606-46b8-ab07-1d9d1da0638a&pf_rd_p=679481c3-2bf4-4843-80c0-ffb319282e84&pf_rd_r=4P616PM81J9XS11TKPNQ&pd_rd_wg=EzSoQ&pd_rd_r=ecab769a-591f-4380-b8f7-d6bdfe0bed26&pd_rd_i=B08W9PXT88"
HEADERS = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9,zh-TW;q=0.8,zh-HK;q=0.7,zh;q=0.6",
}

response = requests.get(URL, headers=HEADERS)

soup = BeautifulSoup(response.text, "html.parser")

# Find the HTML element that contains the price
# Convert to floating point number
price = float(f"{soup.find(class_="a-price-whole").text}{soup.find(class_="a-price-fraction").text}")

# ====================== Send an Email ===========================

# Get the product title
title = soup.find(id="productTitle").get_text().strip()
print(title)
print(price)

# Set the price below which you would like to get a notification
BUY_PRICE = 15

if price < BUY_PRICE:
    message=f"{title} is on sale for {price}!"
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=RECIPIENT_EMAIL,
            msg=f"Subject:Amazon Price Alert!\n\n{message}\n{URL}".encode("utf-8"),
        )
        connection.close()