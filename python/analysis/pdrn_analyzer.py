import pandas as pd

EFFICACY_MAP = {
    "재생": ["재생", "회복", "리페어"],
    "보습": ["보습", "수분", "촉촉"],
    "진정": ["진정", "붉은기", "쿨링"]
}

NEGATIVE_TERMS = ["따갑", "자극", "건조"]

def analyze_review_sentiment(text):
    result = {"efficacy": [], "sentiment": "neutral"}
    
    for k, words in EFFICACY_MAP.items():
        if any(w in text for w in words):
            result["efficacy"].append(k)
            
    if any(n in text for n in NEGATIVE_TERMS):
        result["sentiment"] = "negative"
    else:
        result["sentiment"] = "positive"
        
    return result

def generate_pdrn_report(conn):
    # Mock data loading
    # In real scenario:
    # products = pd.read_sql("SELECT ... FROM products WHERE ingredient_text LIKE '%PDRN%'", conn)
    # reviews = pd.read_sql("SELECT ... FROM reviews ...", conn)
    
    # Mocking for structure
    reviews_data = {
        "review_text": [
            "PDRN 성분이 들어서 재생이 잘 되는 것 같아요. 촉촉해요.",
            "바르고 나서 너무 따갑고 자극적이었어요.",
            "진정 효과가 있어요. 붉은기가 가라앉음."
        ],
        "rating": [5, 1, 4]
    }
    review_df = pd.DataFrame(reviews_data)
    
    # Apply analysis
    analysis_results = review_df["review_text"].apply(analyze_review_sentiment)
    review_df["efficacy"] = analysis_results.apply(lambda x: x["efficacy"])
    review_df["sentiment"] = analysis_results.apply(lambda x: x["sentiment"])
    
    summary = []
    
    for eff in EFFICACY_MAP.keys():
        # Filter rows where efficacy list contains the specific efficacy
        subset = review_df[review_df["efficacy"].apply(lambda x: eff in x)]
        
        total = len(subset)
        if total == 0:
            continue
            
        pos = len(subset[subset["sentiment"] == "positive"])
        neg = len(subset[subset["sentiment"] == "negative"])
        
        summary.append({
            "효능": eff,
            "긍정 비율": round(pos / total * 100, 1),
            "부정 비율": round(neg / total * 100, 1),
            "대표 코멘트": subset["review_text"].head(3).tolist()
        })
        
    return pd.DataFrame(summary)
