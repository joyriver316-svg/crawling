import schedule
import time
from crawler.crawler import get_driver, crawl_product_list, crawl_product_detail, crawl_reviews
from crawler.saver import get_connection, save_product, save_review
# Define target categories 
# (In a real scenario, this list would be extensive or dynamic)
TARGET_CATEGORIES = [
    "https://www.oliveyoung.co.kr/store/display/getMCategoryList.do?dispCatNo=10000010001", # Skin Care example
    # Add more...
]

def run_crawler():
    print("Starting crawler job...")
    conn = get_connection()
    driver = get_driver()
    
    try:
        for cat_url in TARGET_CATEGORIES:
            products = crawl_product_list(driver, cat_url)
            
            for p in products:
                print(f"Processing {p['product_name']}...")
                
                # Get details
                headline, ingredients = crawl_product_detail(driver, p['product_url'])
                p['ingredient_text'] = ingredients
                # Save product
                save_product(conn, p)
                
                # Get reviews (Assuming we are still on the page or navigated back, 
                # crawler.py's crawl_product_detail navigates to the url)
                # We are already on the page from crawl_product_detail
                reviews = crawl_reviews(driver)
                for r in reviews:
                    # We need product_id to save review. 
                    # In a real app, save_product should return the ID.
                    # simplified for this script.
                    pass
                
                time.sleep(5) # Delay between products
            
            time.sleep(10) # Delay between categories
            
    except Exception as e:
        print(f"Job failed: {e}")
    finally:
        if driver:
            driver.quit()
        if conn:
            conn.close()
    print("Job finished.")

if __name__ == "__main__":
    # Schedule to run every day
    schedule.every().day.at("02:00").do(run_crawler)
    
    # Run once immediately for testing/demonstration
    run_crawler()

    while True:
        schedule.run_pending()
        time.sleep(60)
