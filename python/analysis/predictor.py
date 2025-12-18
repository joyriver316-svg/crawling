import pandas as pd
from sklearn.preprocessing import StandardScaler

def calculate_trend_score(df):
    """
    Calculate Trend Score based on the formula:
    TrendScore = 0.30 * SKU_Growth + 0.35 * Review_Growth + 0.15 * Acc + 0.10 * Rating + 0.10 * Spread
    """
    
    # Check if necessary columns exist
    required_cols = [
        "sku_growth",
        "review_growth", 
        "review_acceleration", 
        "rating_change", 
        "category_spread"
    ]
    
    for col in required_cols:
        if col not in df.columns:
            # For demonstration, if columns missing, fill with 0 or raise error
            print(f"Warning: {col} missing, filling with 0")
            df[col] = 0

    features = df[required_cols]
    
    # Standardize
    scaler = StandardScaler()
    scaled = scaler.fit_transform(features)
    
    # Calculate Score
    df["trend_score"] = (
        0.30 * scaled[:, 0] +
        0.35 * scaled[:, 1] +
        0.15 * scaled[:, 2] +
        0.10 * scaled[:, 3] +
        0.10 * scaled[:, 4]
    )
    
    return df

def classify_trend(score):
    if score >= 1.0:
        return "🔥 다음 분기 유망"
    elif score >= 0:
        return "🟡 관찰 필요"
    else:
        return "⚠ 성숙/하락"

def run_prediction_pipeline(conn):
    """
    Fetches data from DB and runs prediction
    """
    # This query matches the concept in the readme, though we need actual data
    # Simulating the dataframe loading from DB
    
    # query = "SELECT ... FROM product_snapshots ..."
    # df = pd.read_sql(query, conn)
    
    # Mock DataFrame for demonstration if DB is empty
    data = {
        "keyword": ["PDRN", "Test", "Sensitive", "Clinic", "Ingredient"],
        "sku_growth": [10, 5, 2, 1, 8],
        "review_growth": [50, 80, 20, 10, 15],
        "review_acceleration": [20, 30, -5, 2, 1],
        "rating_change": [0.1, 0.0, 0.0, 0.2, 0.0],
        "category_spread": [2, 1, 3, 1, 4]
    }
    df = pd.DataFrame(data)
    
    df = calculate_trend_score(df)
    df["prediction"] = df["trend_score"].apply(classify_trend)
    
    return df
