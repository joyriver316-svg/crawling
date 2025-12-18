-- 1. products table
CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(255),
    brand VARCHAR(255),
    category_lv1 VARCHAR(100),
    category_lv2 VARCHAR(100),
    category_lv3 VARCHAR(100),
    price INTEGER,
    discount_rate INTEGER,
    is_bundle BOOLEAN,
    is_refill BOOLEAN,
    volume VARCHAR(50),
    launch_date DATE,
    ingredient_text TEXT,
    product_url TEXT,
    thumbnail_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. reviews table
CREATE TABLE IF NOT EXISTS reviews (
    review_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INTEGER,
    rating INTEGER,
    review_text TEXT,
    review_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- 3. product_snapshots table
CREATE TABLE IF NOT EXISTS product_snapshots (
    snapshot_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INTEGER,
    snapshot_date DATE,
    review_count INTEGER,
    avg_rating DECIMAL(3, 2),
    price INTEGER,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- 4. keyword_map table
CREATE TABLE IF NOT EXISTS keyword_map (
    keyword VARCHAR(100),
    keyword_type VARCHAR(50), 
    regex_pattern TEXT
);

-- 5. sentiment_dict table
CREATE TABLE IF NOT EXISTS sentiment_dict (
    term VARCHAR(100),
    sentiment VARCHAR(50), 
    category VARCHAR(50) 
);
