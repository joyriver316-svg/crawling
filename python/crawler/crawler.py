import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from crawler.config import CRAWL_DELAY, ITEMS_PER_CATEGORY

import time
import random
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from crawler.config import CRAWL_DELAY, ITEMS_PER_CATEGORY

def get_driver():
    options = uc.ChromeOptions()
    
    # User-Agent handling (UC handles this well usually, but explicit doesn't hurt if valid)
    # Using a modern UA as requested
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36')
    
    # Headless handling
    # note: use_subprocess=True often helps with headless detection issues in UC
    # options.add_argument('--headless=new') # Commented out for now to ensure it works, UC headless is tricky
    
    # Essential options for stability
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument("--window-size=1920,1080")
    
    try:
        # Detected Chrome version: 143.0.7499.146 (Canary/Dev) from previous steps
        # UC tries to patch the driver matching the browser.
        # If 143 is not supported by UC yet, this might crash.
        # force check browser executable path if needed.
        
        driver = uc.Chrome(options=options, version_main=None) # version_main=None lets UC auto-detect
        return driver
    except Exception as e:
        print(f"UC Driver init failed: {e}")
        raise e

def random_sleep(min_seconds=2, max_seconds=5):
    time.sleep(random.uniform(min_seconds, max_seconds))

def crawl_product_list(driver, category_url):
    print(f"Crawling category (UC): {category_url}")
    driver.get(category_url)
    random_sleep(3, 6)

    products = []
    try:
        # Wait for items to load
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "li.prd_info"))
        )
        
        items = driver.find_elements(By.CSS_SELECTOR, "li.prd_info")
        target_items = items[:ITEMS_PER_CATEGORY]

        for item in target_items:
            try:
                # Scroll into view to mimic human
                driver.execute_script("arguments[0].scrollIntoView();", item)
                random_sleep(0.5, 1.5)
                
                brand = item.find_element(By.CSS_SELECTOR, ".tx_brand").text
                name = item.find_element(By.CSS_SELECTOR, ".tx_name").text
                price = item.find_element(By.CSS_SELECTOR, ".tx_cur strong").text.replace(",", "")
                url = item.find_element(By.CSS_SELECTOR, "a.prd_thumb").get_attribute("href")

                products.append({
                    "brand": brand,
                    "product_name": name,
                    "price": int(price) if price.isdigit() else 0,
                    "product_url": url
                })
            except Exception as e:
                # print(f"Error parsing item: {e}")
                continue
                
    except Exception as e:
        print(f"Error loading category list: {e}")

    return products

def crawl_product_detail(driver, product_url):
    driver.get(product_url)
    random_sleep(2, 4)

    headline = ""
    ingredients = ""

    try:
        # Try to find headline
        headline = driver.find_element(By.CSS_SELECTOR, "#artcInfo .txt").text
    except:
        pass

    try:
        # Try finding ingredients - logic from readme
        # Often tucked in a tab "전성분"
        # Since we are using Selenium, we might need to click the tab if it's dynamic
        # But let's try reading the DOM first.
        try:
            # Check if tab click is needed
            # Assuming logic: click tab id 'artcDetailInfo' or similar if structure implies
            # For now, stick to direct find as typically OY renders these in DOM but hidden
            elem = driver.find_element(By.XPATH, "//dt[contains(text(), '전성분')]/following-sibling::dd")
            ingredients = elem.text
        except:
            # Fallback for hidden text
            ingredients = driver.execute_script("return document.body.innerText")[:200] # dummy fallback if desperate
            pass
            
    except:
        pass

    return headline, ingredients

def crawl_reviews(driver, limit=50):
    reviews = []
    # Review tab click
    try:
        # Selector for Review Tab - heuristic
        # checking generic 'review' text in a link
        tabs = driver.find_elements(By.CSS_SELECTOR, "ul.tab_menu li a")
        for tab in tabs:
            if "리뷰" in tab.text:
                tab.click()
                random_sleep(1, 2)
                break
    except:
        pass
        
    try:
        items = driver.find_elements(By.CSS_SELECTOR, "li.review_list")[:limit]
        for item in items:
            try:
                rating_str = item.find_element(By.CSS_SELECTOR, ".review_point").text.replace("점", "")
                text = item.find_element(By.CSS_SELECTOR, ".txt_inner").text
                date = item.find_element(By.CSS_SELECTOR, ".date").text
                
                reviews.append({
                    "rating": int(rating_str) if rating_str.isdigit() else 5,
                    "review_text": text,
                    "review_date": date
                })
            except:
                continue
    except:
        pass

    return reviews
