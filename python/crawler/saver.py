import pymysql
from crawler.config import DB_CONFIG

def get_connection():
    try:
        conn = pymysql.connect(
            host=DB_CONFIG['host'],
            port=DB_CONFIG['port'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            db=DB_CONFIG['dbname'],
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        return conn
    except Exception as e:
        print(f"Error connecting to DB: {e}")
        return None

def save_product(conn, product):
    if not conn:
        return
    
    try:
        cur = conn.cursor()
        # MySQL upsert syntax
        sql = """
            INSERT INTO products (product_name, brand, price, product_url)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE 
                price = VALUES(price),
                brand = VALUES(brand)
        """
        cur.execute(sql, (product["product_name"], product["brand"], product["price"], product["product_url"]))
        
        # In MySQL, to get the last inserted ID:
        # product_id = cur.lastrowid
        
        conn.commit()
        cur.close()
    except Exception as e:
        print(f"Error saving product: {e}")
        conn.rollback()

def save_review(conn, product_id, review):
    if not conn:
        return

    try:
        cur = conn.cursor()
        sql = """
            INSERT INTO reviews (product_id, rating, review_text, review_date)
            VALUES (%s, %s, %s, %s)
        """
        cur.execute(sql, (product_id, review["rating"], review["review_text"], review["review_date"]))
        conn.commit()
        cur.close()
    except Exception as e:
        print(f"Error saving review: {e}")
        conn.rollback()
