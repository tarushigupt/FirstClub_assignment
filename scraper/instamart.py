from playwright.sync_api import sync_playwright
import time

def scrape_instamart():
    products = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://instamart.com/s/?q=bread", timeout=60000)

        time.sleep(5)  # rate limiting

        items = page.query_selector_all("div[data-test-id='product-card']")

        for item in items[:30]:
            try:
                name = item.query_selector("div").inner_text()
                price = item.query_selector("span").inner_text().replace("₹", "")
                products.append({
                    "platform": "Instamart",
                    "name": name,
                    "price": float(price)
                })
            except:
                continue

        browser.close()

    return products
