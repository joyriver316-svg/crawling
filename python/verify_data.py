import pymysql
import pandas as pd
from crawler.config import DB_CONFIG

def verify():
    conn = pymysql.connect(
        host=DB_CONFIG['host'],
        port=DB_CONFIG['port'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password'],
        db=DB_CONFIG['dbname'],
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    print("--- Products ---")
    df_p = pd.read_sql("SELECT * FROM products LIMIT 5", conn)
    print(df_p[["product_name", "brand", "price"]])
    
    print("\n--- Reviews ---")
    df_r = pd.read_sql("SELECT * FROM reviews LIMIT 5", conn)
    print(df_r[["review_text", "rating"]])
    
    conn.close()

if __name__ == "__main__":
    verify()
