from scraper.blinkit import scrape_blinkit
from scraper.zepto import scrape_zepto
from scraper.instamart import scrape_instamart
from matcher import match_products
from dashboard import run_dashboard
from mock_data import get_mock_data

def main():
    blinkit = scrape_blinkit()
    zepto = scrape_zepto()
    instamart = scrape_instamart()

    print("Blinkit:", len(blinkit))
    print("Zepto:", len(zepto))
    print("Instamart:", len(instamart))

    combined = blinkit + zepto + instamart
    combined = get_mock_data()
    matched_df = match_products(combined)
    print(matched_df)

    matched_df.to_csv("bread_price_comparison.csv", index=False)
    run_dashboard(matched_df)

if __name__ == "__main__":
    main()
