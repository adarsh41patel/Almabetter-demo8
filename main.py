from playwright.sync_api import sync_playwright
from datetime import date
import pandas as pd

from config import *
from scraper.category import get_products
from scraper.product import extract_product

rows = []
sr = 1

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(CATEGORY_URL)

    product_links = get_products(page)

    for link in product_links:
        products = extract_product(page, link)

        for pdt in products:
            rows.append({
                "Sr.": sr,
                "Country": COUNTRY,
                "Retailer": RETAILER,
                "Category": CATEGORY,
                "Subcategory": pdt[1],
                "SKU": f"SKU-{sr}",
                "Product Name": pdt[0],
                "Variant": pdt[2],
                "Original Price": pdt[3],
                "Discounted Price": pdt[3],
                "Currency": CURRENCY,
                "In Stock": "Yes",
                "Product URL": link,
                "Image URL": pdt[4],
                "User Name": USER_NAME,
                "Date": str(date.today())
            })
            sr += 1

    browser.close()

df = pd.DataFrame(rows)
df.to_excel("output/data.xlsx", index=False)
print("✅ Done")
