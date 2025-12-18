import random
from datetime import datetime, timedelta
from crawler.saver import get_connection, save_product, save_review

def generate_mock_data():
    conn = get_connection()
    if not conn:
        print("DB Connection failed")
        return

    print("Generating mock data...")

    keywords = ["PDRN", "시카", "비타민", "레티놀", "히알루론산"]
    brands = ["아비브", "토리든", "닥터지", "메디힐", "아이소이"]
    products = []

    # Generate Products
    for i in range(200):
        kw = random.choice(keywords)
        brand = random.choice(brands)
        p_name = f"{brand} {kw} {random.choice(['세럼', '앰플', '크림', '토너'])} {random.randint(30, 100)}ml"
        
        product = {
            "product_name": p_name,
            "brand": brand,
            "price": random.randint(15000, 50000),
            "product_url": f"https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=MOCK{i}"
        }
        
        # Save product
        try:
            # We need to hack save_product to return ID or query it back
            # For this mock, let's just insert and then query back by url
            save_product(conn, product)
            
            with conn.cursor() as cur:
                cur.execute("SELECT product_id FROM products WHERE product_url = %s", (product["product_url"],))
                pid = cur.fetchone()['product_id']
                
                # Generate Reviews
                for _ in range(random.randint(5, 20)):
                    review = {
                        "rating": random.randint(1, 5),
                        "review_text": f"이 {kw} 제품 정말 {random.choice(['좋아요', '별로에요', '그저 그래요', '촉촉해요', '진정돼요'])}. {random.choice(['재구매 의사 있음', '자극적임', '순해요'])}",
                        "review_date": (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y.%m.%d")
                    }
                    save_review(conn, pid, review)
                    
        except Exception as e:
            print(f"Error processing mock item: {e}")

    conn.close()
    print("Mock data generation complete.")

if __name__ == "__main__":
    generate_mock_data()
