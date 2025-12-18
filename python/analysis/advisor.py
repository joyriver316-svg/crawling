def generate_product_proposal(keyword, growth_rate):
    """
    Generates a product proposal based on the keyword analysis.
    """
    
    # Template logic based on Readme
    
    products_map = {
        "PDRN": {
            "product": "가벼운 젤 타입의 재생 세럼",
            "ingredients": "PDRN과 판테놀",
            "timing": "시술 후 또는 야간 케어",
            "benefit": "자극 없이 회복 체감"
        },
        "저자극": {
            "product": "즉각 진정형 앰플",
            "ingredients": "병풀과 베타글루칸",
            "timing": "세안 직후",
            "benefit": "따가움 완화"
        }
        # Add more mappings as needed
    }
    
    # Default fallback
    info = products_map.get(keyword, {
        "product": "맞춤형 솔루션",
        "ingredients": "핵심 효능 성분",
        "timing": "데일리 케어",
        "benefit": "피부 개선 효과"
    })
    
    template = f"""
[기획 제안서]
최근 올리브영 내 '{keyword}' 키워드는
분기 대비 {growth_rate}%의 높은 성장률을 보이며,
소비자 관심이 빠르게 확대되고 있다.

[문제 인식]
기존 제품들은 사용감이나 효능 체감 면에서
민감 소비자의 니즈를 완전히 충족시키지 못하고 있다.

[제품 제안]
이에 {info['ingredients']}을 중심으로 한
{info['product']}을 제안한다.

[차별화 포인트]
본 제품은 {info['timing']}에 최적화되어 있으며,
{info['benefit']}을 통해
기존 제품 대비 차별화된 경쟁력을 가진다.
"""
    return template.strip()

def run_advisor(df_predictions):
    """
    Takes the prediction dataframe and generates proposals for 'Promising' keywords
    """
    proposals = []
    
    # Filter for promising keywords
    targets = df_predictions[df_predictions["prediction"].str.contains("유망")]
    
    for index, row in targets.iterrows():
        keyword = row["keyword"]
        growth = row["review_growth"] # Using review growth as proxy
        
        proposal = generate_product_proposal(keyword, growth)
        proposals.append({
            "keyword": keyword,
            "proposal": proposal
        })
        
    return proposals
