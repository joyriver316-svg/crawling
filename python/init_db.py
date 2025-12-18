from crawler.saver import get_connection

def init_db():
    conn = get_connection()
    if not conn:
        print("Failed to connect.")
        return

    try:
        with open('crawler/schema.sql', 'r', encoding='utf-8') as f:
            schema_sql = f.read()
        
        # Split by commands safely (simple split by ;)
        commands = schema_sql.split(';')
        
        with conn.cursor() as cur:
            for command in commands:
                if command.strip():
                    cur.execute(command)
        
        conn.commit()
        print("Tables initialized successfully.")
        
    except Exception as e:
        print(f"Error initializing DB: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
