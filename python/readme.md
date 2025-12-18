나는 올리브영 크롤링하여 AI를 활용한 데이터분석 및 리보트를 만드는 서비스를 만들려고해.
크롤링할때 올리브영에서 접속을 막을꺼라 우회하는 방법으로 만들어줘.
카테고리별로 10건씩 약간의 시차를 두고 시도해줘.

DB정보는 다음과 같아 
db 접속정보
   ip : 1.234.5.214:3306
   id : crawling
   pw : Elvlfoq@1
   db : crawling
   

1. 크로링 대상 분석 
2. 크롤링 스키마/구조예시/파이프라인
3. 실제 올리브영 HTML 기준 셀렉터 설계
4. Selenium 코드/키워드성장률공식/리포트자동생성
5. 다음 분기 유망 키워드 예측 모델
6. 키워드기반 추천/자동기획서 생성

--

1.크로링 대상 분석 

## **① 공통으로 반드시 필요한 기본 데이터 (전 분석 공용)**

### **1. 상품 메타데이터 (Product Master)**

**크롤링 대상**

- 상품명
- 브랜드명
- 카테고리(대/중/소)
- 출시일(또는 등록일)
- 가격 / 할인 여부
- 용량 / SKU 옵션 (SKU :재고관리하는 가장 낮은 단위)
- 태그(기능성, 저자극, 민감, 테스트 등)

**왜 필요한가**

- 신규 SKU 수, SKU 성장률 계산
- 카테고리·키워드별 분류
- 번들/리필/세트 여부 판단

**연결되는 분석**

- 키워드별 성장 인사이트 (SKU 증감)
- 급성장 브랜드 구조 분석
- 아마존 유망 카테고리와의 비교 기준

---

### **2. 리뷰 데이터 (Time-series)**

**크롤링 대상**

- 리뷰 개수 (누적 + 날짜별)
- 리뷰 작성 날짜
- 평점
- 리뷰 텍스트
- 베스트 리뷰 여부

**왜 필요한가**

- “수요 성장률”의 핵심 지표
- 단순 인기 vs 실제 반응 구분

**연결되는 분석**

- 키워드별 리뷰 성장률
- PDRN 소비자 반응(긍/부정)
- 급성장 브랜드 선별 기준

---

## **② PDRN 소비자 반응 분석을 위한 추가 데이터**

### **3. 전성분(INCI) 데이터**

**크롤링 대상**

- 전성분 텍스트
- 기능성 성분 포함 여부 (PDRN, 소듐DNA 등)

**왜 필요한가**

- “PDRN 제품” 필터링
- 효능별(재생/보습/진정 등) 군집화

### **4. 리뷰 텍스트 (NLP용)**

**추가로 필요한 처리**

- 긍/부정 감성 분류
- 효능 키워드 추출
    
    (재생, 붉은기, 장벽, 따가움, 잔여감 등)
    

**연결되는 분석**

- 긍·부정 Top 3 코멘트
- 효능별 반응 비율
- “효과 있음 vs 체감 없음” 구분

---

## **③ 아마존 미국 유망 카테고리 분석을 위한 데이터**

### **5. 카테고리별 SKU 수 변화**

**크롤링 대상**

- 분기별 카테고리 내 상품 수
- 신규 상품 등록 수

**왜 필요한가**

- 공급 성장률(Supply Growth) 계산

### **6. 카테고리별 리뷰 총량 변화**

**크롤링 대상**

- 카테고리 전체 리뷰 수 (기간별)

**왜 필요한가**

- 수요 성장률(Demand Growth) 계산

**연결되는 분석**

- “수요 ↑ / 공급 ↓” 구간 포착
- K-뷰티 신규 진입 기회 판단

---

## **④ 급성장 세럼 브랜드 성공 포인트 분석용 데이터**

### **7. 상품 썸네일 이미지**

**크롤링 대상**

- 메인 이미지
- 상세페이지 첫 이미지

**분석 포인트**

- 배경 색상 (밝음/어두움)
- 인물 모델 사용 여부
- 번들/1+1/할인 배지 존재
- 3단 구성 여부

### **8. 상품명 & 상세 카피**

**크롤링 대상**

- 상품명 전체 텍스트
- 상세페이지 상단 문구

**분석 포인트**

- 단어 수(3~5단어)
- 프로모션 단어(1+1, 단독, 런칭)
- 효능 키워드 위치(상/중/하)

**연결되는 분석**

- “잘 되는 세럼의 공식”
- 상세페이지 구조 가이드

---

## **⑤ 키워드별 성장 인사이트를 위한 핵심 데이터**

### **9. 키워드 태그 / 텍스트 매칭**

**키워드 예**

- 클리닉, 테스트, 저자극, 민감, 성분, 크림

**크롤링 방식**

- 상품명 + 태그 + 설명 텍스트에서 키워드 매칭
- 키워드 포함 상품 수 (분기별)

### **10. 키워드별 리뷰 성장**

**크롤링 대상**

- 키워드 포함 상품들의 리뷰 총합
- 기간별 변화량

**연결되는 분석**

- 키워드별 SKU 성장률
- 키워드별 리뷰 성장률
- “말만 유행 vs 실제 반응” 구분

---

## **⑥ 정리하면: 올리브영 기준 최소 크롤링 세트**

```
[상품]
- 상품ID, 브랜드, 카테고리
- 출시/등록일
- 가격, 할인, 세트 여부
- 전성분

[리뷰]
- 리뷰 수 (날짜 포함)
- 리뷰 텍스트
- 평점

[콘텐츠]
- 썸네일 이미지
- 상품명
- 상세페이지 상단 카피

[시간]
- 분기(Q2/Q3 등) 기준 스냅샷

```

---

## **핵심 요약 (한 줄)**

> “SKU(공급) + 리뷰(수요) + 성분/키워드(의미) + 비주얼/카피(전략)”이 네 가지를 동시에 크롤링해야 지금 만든 모든 분석이 가능해집니다.
>

2. 크롤링 스키마/구조예시/파이프라인

# **① 크롤링 스키마 (DB 테이블 설계)**

## **1️⃣ products (상품 마스터)**

```sql
products
- product_id (PK)
- product_name
- brand
- category_lv1
- category_lv2
- category_lv3
- price
- discount_rate
- is_bundle (BOOLEAN)
- is_refill (BOOLEAN)
- volume
- launch_date
- ingredient_text
- product_url
- thumbnail_url
- created_at

```

📌 **핵심 역할**

- SKU 수 / 신규 SKU 계산
- 카테고리·키워드 분류
- PDRN / 기능성 필터링

---

## **2️⃣ reviews (리뷰 원본)**

```sql
reviews
- review_id (PK)
- product_id (FK)
- rating
- review_text
- review_date
- created_at

```

📌 **핵심 역할**

- 수요 성장률 계산
- 긍·부정 분석
- 키워드 반응 추출

---

## **3️⃣ product_snapshots (시간 스냅샷)**

```sql
product_snapshots
- snapshot_id (PK)
- product_id (FK)
- snapshot_date
- review_count
- avg_rating
- price

```

📌 **핵심 역할**

- Q2 → Q3 변화 계산
- 리뷰 성장률
- 가격/할인 변화 추적

---

## **4️⃣ keyword_map (분석용 키워드 사전)**

```sql
keyword_map
- keyword
- keyword_type-- clinic / test / sensitive / ingredient 등
- regex_pattern

```

📌 **핵심 역할**

- 키워드별 SKU 집계
- 키워드별 리뷰 집계

---

## **5️⃣ sentiment_dict (감성 사전, 선택)**

```sql
sentiment_dict
- term
- sentiment-- positive / negative
- category-- hydration / irritation / repair 등

```

📌 **핵심 역할**

- PDRN 소비자 반응 분석 자동화

---

# **② 🐍 파이썬 크롤링 구조 (실전용)**

## **전체 구조**

```
crawler/
 ├─ crawler.py
 ├─ parser.py
 ├─ saver.py
 ├─ scheduler.py
 └─ config.py

```

---

## **1️⃣ crawler.py (페이지 수집)**

```python
import requests
from bs4import BeautifulSoup

deffetch_product_list(category_url):
    html = requests.get(category_url).text
    soup = BeautifulSoup(html,"html.parser")
return soup.select(".product-item")

```

---

## **2️⃣ parser.py (데이터 추출)**

```python
defparse_product(item):
return {
"product_name": item.select_one(".prd_name").text,
"brand": item.select_one(".brand").text,
"price":int(item.select_one(".price").text.replace(",","")),
"product_url": item.a["href"]
    }

```

---

## **3️⃣ 리뷰 크롤링**

```python
defparse_review(review):
return {
"rating": review["data-score"],
"review_text": review.select_one(".txt").text,
"review_date": review.select_one(".date").text
    }

```

---

## **4️⃣ saver.py (DB 저장)**

```python
import psycopg2

defsave_product(conn, product):
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO products (product_name, brand, price)
        VALUES (%s, %s, %s)
    """, (product["product_name"], product["brand"], product["price"]))
    conn.commit()

```

---

## **5️⃣ scheduler.py (주기 실행)**

```python
import schedule, time

schedule.every().day.do(run_crawler)

whileTrue:
    schedule.run_pending()
    time.sleep(60)

```

---

# **③ 📊 엑셀 자동 생성 파이프라인**

## **전체 흐름**

```
[크롤링]
   ↓
[DB 저장]
   ↓
[분석 쿼리]
   ↓
[Pandas DataFrame]
   ↓
[Excel Export]

```

---

## **1️⃣ 키워드별 성장 인사이트**

```python
df = pd.read_sql("""
SELECT keyword,
       COUNT(DISTINCT product_id) AS sku_count,
       SUM(review_count) AS reviews
FROM keyword_products
GROUP BY keyword
""", conn)

```

---

## **2️⃣ PDRN 소비자 반응 분석**

```python
df = pd.read_sql("""
SELECT efficacy,
       AVG(sentiment_score),
       COUNT(*) AS review_count
FROM reviews
WHERE product_id IN (
  SELECT product_id FROM products
  WHERE ingredient_text ILIKE '%PDRN%'
)
GROUP BY efficacy
""", conn)

```

---

## **3️⃣ 급성장 세럼 브랜드 성공 포인트**

```python
df = pd.read_sql("""
SELECT brand,
       COUNT(*) FILTER (WHERE is_bundle) / COUNT(*) AS bundle_ratio
FROM products
GROUP BY brand
ORDER BY bundle_ratio DESC
""", conn)

```

---

## **4️⃣ 아마존 유망 카테고리 스타일 분석**

(올리브영 버전)

```python
df = pd.read_sql("""
SELECT category_lv2,
       COUNT(*) AS sku_growth,
       SUM(review_count) AS demand_growth
FROM product_snapshots
GROUP BY category_lv2
""", conn)

```

---

## **5️⃣ 엑셀로 자동 저장**

```python
with pd.ExcelWriter("oliveyoung_analysis.xlsx")as writer:
    df_pdrn.to_excel(writer, sheet_name="PDRN 소비자 반응")
    df_keyword.to_excel(writer, sheet_name="키워드 성장")
    df_serum.to_excel(writer, sheet_name="급성장 세럼 공식")

```

---

# **🔑 핵심 요약 (아주 중요)**

> 이 파이프라인 하나면지금 만든 4개 리포트 전부 자동 생성분기별 트렌드 비교 가능“느낌 분석”이 아니라 수치 기반 기획 자료 완성
>
3
# **실제 올리브영 HTML 기준 셀렉터 설계**

> ⚠️ 주의올리브영은 CSR + 부분적 동적 렌더링이라👉 상품 리스트·기본 정보는 requests 가능👉 리뷰/상세는 Selenium 또는 Playwright 권장
> 

---

3. 실제 올리브영 HTML 기준 셀렉터 설계

## **1-1. 상품 리스트 페이지 (카테고리)**

### **수집 URL 예시**

```
https://www.oliveyoung.co.kr/store/display/getMCategoryList.do?dispCatNo=10000010001

```

### **핵심 셀렉터**

```html
<liclass="prd_info">
<aclass="prd_thumb">...</a>
<spanclass="tx_brand">브랜드</span>
<pclass="tx_name">상품명</p>
<spanclass="tx_cur"><strong>가격</strong></span>
</li>

```

### **Python (requests + bs4)**

```python
item = li
brand = item.select_one(".tx_brand").text.strip()
name = item.select_one(".tx_name").text.strip()
price = item.select_one(".tx_cur strong").text.replace(",","")
url = item.select_one("a.prd_thumb")["href"]

```

📌 **여기서 확보**

- product_id (URL에서 파싱)
- 브랜드
- 상품명
- 가격
- 카테고리 위치

---

## **1-2. 상품 상세 페이지 (성분·카피)**

### **핵심 영역**

- 상품 설명 상단
- 전성분 탭

```html
<divid="artcInfo">
<pclass="txt">상단 카피</p>
</div>

<divid="artcDetail">
<dl>
<dt>전성분</dt>
<dd>정제수, 병풀추출물, ...</dd>
</dl>
</div>

```

```python
copy = soup.select_one("#artcInfo .txt").text
ingredients = soup.select_one("#artcDetail dd").text

```

📌 **여기서 확보**

- 성분 텍스트 (PDRN 필터 핵심)
- 효능 키워드
- 카피 구조 분석용 데이터

---

## **1-3. 리뷰 영역 (Selenium)**

```html
<liclass="review_list">
<spanclass="review_point">5</span>
<pclass="txt_inner">리뷰 내용</p>
<spanclass="date">2025.08.12</span>
</li>

```

```python
rating = li.select_one(".review_point").text
text = li.select_one(".txt_inner").text
date = li.select_one(".date").text

```

📌 **여기서 확보**

- 리뷰 수 (날짜별)
- 리뷰 텍스트 (NLP)
- 평점

---

# **2️⃣ 키워드·효능 사전 설계 (분석의 심장)**

> ❗ 이 사전이 없으면“데이터는 있는데 인사이트가 없는 상태”가 됨
> 

---

## **2-1. 키워드 사전 (keyword_map)**

```python
KEYWORD_MAP = {
"clinic": ["클리닉","병원","홈클리닉","피부과"],
"test": ["테스트","임상","인체적용","실험"],
"sensitive": ["민감","저자극","무자극","순함"],
"ingredient": ["성분","클린","무첨가","전성분"],
"cream": ["크림","장벽","보습"],
}

```

📌 사용처

- 키워드별 SKU 성장
- 키워드별 리뷰 성장

---

## **2-2. 효능 사전 (PDRN 분석용)**

```python
EFFICACY_MAP = {
"재생": ["재생","회복","복구","리페어"],
"보습": ["보습","수분","촉촉"],
"진정": ["진정","붉은기","쿨링"],
"탄력": ["탄력","주름","리프팅"]
}

```

---

## **2-3. 감성 사전 (긍/부정)**

```python
SENTIMENT = {
"positive": ["좋다","효과","만족","부드럽다"],
"negative": ["따갑","건조","자극","별로"]
}

```

📌 결과

- PDRN 긍·부정 Top 3
- 효능별 반응 비율 자동 산출

---

# **3️⃣ 대시보드 / 자동 리포트 구조**

> 엑셀 → 대시보드까지 확장 가능하게 설계
> 

---

## **3-1. 분석 결과 테이블 생성**

```python
df_keyword = analyze_keyword_growth()
df_pdrn = analyze_pdrn_sentiment()
df_serum = analyze_serum_structure()

```

---

## **3-2. 엑셀 자동 생성 (멀티 시트)**

```python
with pd.ExcelWriter("oliveyoung_auto_report.xlsx")as writer:
    df_pdrn.to_excel(writer, sheet_name="PDRN 소비자 반응")
    df_keyword.to_excel(writer, sheet_name="키워드별 성장")
    df_serum.to_excel(writer, sheet_name="급성장 세럼 공식")

```

---

## **3-3. 대시보드 확장 (선택)**

### **Streamlit 예시**

```python
st.title("Olive Young Trend Monitor")
st.dataframe(df_keyword)
st.bar_chart(df_keyword["review_growth"])

```

📌 가능해지는 것

- 분기별 트렌드 비교
- 키워드 급등 알림
- “지금 들어가야 할 카테고리” 실시간 포착

 4. Selenium 코드/키워드성장률공식/리포트자동생성

# **실제 Selenium 코드 풀버전**

*(올리브영 상품 + 리뷰 크롤링)*

> ⚠️ 전제Chrome + Selenium페이지 로딩 대기 필수과도한 트래픽 방지를 위해 sleep 사용 권장
> 

---

## **1-1. 기본 세팅**

```python
from seleniumimport webdriver
from selenium.webdriver.common.byimport By
from selenium.webdriver.chrome.optionsimport Options
from selenium.webdriver.support.uiimport WebDriverWait
from selenium.webdriver.supportimport expected_conditionsas EC
import time

```

```python
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver,10)

```

---

## **1-2. 상품 리스트 크롤링 (SKU 수집)**

```python
defcrawl_product_list(category_url):
    driver.get(category_url)
    time.sleep(3)

    products = []
    items = driver.find_elements(By.CSS_SELECTOR,"li.prd_info")

for itemin items:
try:
            brand = item.find_element(By.CSS_SELECTOR,".tx_brand").text
            name = item.find_element(By.CSS_SELECTOR,".tx_name").text
            price = item.find_element(By.CSS_SELECTOR,".tx_cur strong").text.replace(",","")
            url = item.find_element(By.CSS_SELECTOR,"a.prd_thumb").get_attribute("href")

            products.append({
"brand": brand,
"product_name": name,
"price":int(price),
"product_url": url
            })
except:
continue

return products

```

---

## **1-3. 상품 상세 페이지 (성분·카피)**

```python
defcrawl_product_detail(product_url):
    driver.get(product_url)
    time.sleep(2)

try:
        headline = driver.find_element(By.CSS_SELECTOR,"#artcInfo .txt").text
except:
        headline =""

try:
        ingredients = driver.find_element(By.XPATH,"//dt[text()='전성분']/following-sibling::dd").text
except:
        ingredients =""

return headline, ingredients

```

---

## **1-4. 리뷰 크롤링**

```python
defcrawl_reviews(limit=50):
    reviews = []
    time.sleep(2)

    items = driver.find_elements(By.CSS_SELECTOR,"li.review_list")[:limit]

for itemin items:
try:
            rating = item.find_element(By.CSS_SELECTOR,".review_point").text
            text = item.find_element(By.CSS_SELECTOR,".txt_inner").text
            date = item.find_element(By.CSS_SELECTOR,".date").text

            reviews.append({
"rating":int(rating),
"review_text": text,
"review_date": date
            })
except:
continue

return reviews

```

---

# **2️⃣ 키워드 성장률 계산 (SQL / Pandas 공식)**

## **2-1. SQL (분기별 SKU 성장)**

```sql
SELECT
  keyword,
COUNT(DISTINCTCASEWHEN quarter='Q3'THEN product_idEND)-
COUNT(DISTINCTCASEWHEN quarter='Q2'THEN product_idEND)AS new_sku,
  ROUND(
    (COUNT(DISTINCTCASEWHEN quarter='Q3'THEN product_idEND)-
COUNT(DISTINCTCASEWHEN quarter='Q2'THEN product_idEND))
*100.0/
NULLIF(COUNT(DISTINCTCASEWHEN quarter='Q2'THEN product_idEND),0),
1)AS sku_growth_rate
FROM keyword_products
GROUPBY keyword;

```

---

## **2-2. Pandas (리뷰 성장률)**

```python
df = pd.read_sql("SELECT keyword, quarter, review_count FROM keyword_snapshot", conn)

pivot = df.pivot(index="keyword", columns="quarter", values="review_count")

pivot["review_growth_rate"] = (
    (pivot["Q3"] - pivot["Q2"]) / pivot["Q2"] *100
).round(1)

```

📌 **이 결과가 그대로**

→ **`키워드별 성장 인사이트`** 엑셀의 핵심 수치

---

# **3️⃣ PDRN 리포트 자동 생성 스크립트**

## **3-1. PDRN 제품 필터링**

```python
pdrn_products = products_df[
    products_df["ingredient_text"].str.contains("PDRN|소듐 DNA",case=False, na=False)
]

```

---

## **3-2. 리뷰 효능·감성 분석**

```python
EFFICACY = {
"재생": ["재생","회복","리페어"],
"보습": ["보습","수분","촉촉"],
"진정": ["진정","붉은기","쿨링"]
}

NEGATIVE = ["따갑","자극","건조"]

```

```python
defanalyze_review(text):
    result = {"efficacy": [],"sentiment":"neutral"}

for k, wordsin EFFICACY.items():
ifany(win textfor win words):
            result["efficacy"].append(k)

ifany(nin textfor nin NEGATIVE):
        result["sentiment"] ="negative"
else:
        result["sentiment"] ="positive"

return result

```

---

## **3-3. 효능별 요약 생성**

```python
summary = []

for effin EFFICACY.keys():
    subset = review_df[review_df["efficacy"].apply(lambda x: effin x)]

    pos = subset[subset["sentiment"]=="positive"].shape[0]
    neg = subset[subset["sentiment"]=="negative"].shape[0]

    summary.append({
"효능": eff,
"긍정 비율":round(pos / (pos+neg) *100,1),
"부정 비율":round(neg / (pos+neg) *100,1),
"대표 코멘트": subset["review_text"].head(3).tolist()
    })

```

---

## **3-4. 엑셀 자동 생성**

```python
df_pdrn = pd.DataFrame(summary)

with pd.ExcelWriter("PDRN_consumer_report.xlsx")as writer:
    df_pdrn.to_excel(writer, sheet_name="PDRN 소비자 반응", index=False)

```

---

# **✅ 최종 정리 (실무 기준)**

- **1️⃣ Selenium** → 데이터 수집 자동화
- **2️⃣ SQL/Pandas** → 성장률 수치화
- **3️⃣ PDRN 스크립트** → 보고서 자동 생성

👉 이 3개가 연결되면

- *“올리브영 트렌드 리포트 자동 공장”**이 완성됨.



5. 다음 분기 유망 키워드 예측 모델 
# **예측 모델의 기본 철학**

유망 키워드는 **리뷰가 많은 키워드가 아님**

→ 이미 성숙 단계일 수 있음

유망 키워드의 신호는 보통 다음 순서로 나타남:

```
SKU 증가 → 리뷰 증가 가속 → 리뷰 내용 변화 → 카테고리 확산

```

그래서 **단일 지표 예측은 실패**하고,

반드시 **복합 신호 모델**이 필요함.

---

# **1️⃣ 예측에 쓰는 핵심 지표 (Feature 설계)**

## **(A) 공급 신호 (Supply)**

| **지표** | **의미** |
| --- | --- |
| 신규 SKU 증가율 | 브랜드가 먼저 반응했는가 |
| 신규 브랜드 유입 수 | 트렌드 확산 초기 신호 |

```
SKU_Growth = (SKU_Q3 - SKU_Q2) / SKU_Q2

```

---

## **(B) 수요 신호 (Demand)**

| **지표** | **의미** |
| --- | --- |
| 리뷰 성장률 | 실제 소비자 반응 |
| 리뷰 가속도 | 성장 속도가 빨라지는가 |

```
Review_Growth = (Review_Q3 - Review_Q2) / Review_Q2
Acceleration = Review_Growth_Q3 - Review_Growth_Q2

```

---

## **(C) 품질 신호 (Quality)**

| **지표** | **의미** |
| --- | --- |
| 평균 평점 변화 | 기대 대비 만족도 |
| 부정 키워드 비율 | 초기 불만 폭발 여부 |

---

## **(D) 확산 신호 (Spread)**

| **지표** | **의미** |
| --- | --- |
| 카테고리 확장 | 세럼 → 크림 → 토너 |
| 브랜드 다양성 | 인디 → 중가 → 대형 |

---

# **2️⃣ “다음 분기 유망 키워드” 판별 로직**

## **핵심 개념: Early Growth Zone**

다음 분기 유망 키워드는 보통 이 영역에 있음:

| **구분** | **특징** |
| --- | --- |
| SKU 성장 | 중간 이상 |
| 리뷰 성장 | 높음 |
| 리뷰 가속 | 양수 |
| 평점 | 유지 또는 상승 |
| 브랜드 | 아직 과점 아님 |

👉 **이미 너무 큰 키워드는 제외**

---

# **3️⃣ 유망 키워드 점수 모델 (실전용)**

## **3-1. 스코어 공식 (가중합 모델)**

```
TrendScore =
  0.30 × SKU_Growth_Z
+ 0.35 × Review_Growth_Z
+ 0.15 × Review_Acceleration_Z
+ 0.10 × Rating_Stability_Z
+ 0.10 × Category_Spread_Z

```

> Z-score로 표준화 → 규모 차이 제거
> 

---

## **3-2. Pandas 구현 예시**

```python
from sklearn.preprocessingimport StandardScaler

features = df[[
"sku_growth",
"review_growth",
"review_acceleration",
"rating_change",
"category_spread"
]]

scaled = StandardScaler().fit_transform(features)

df["trend_score"] = (
0.30 * scaled[:,0] +
0.35 * scaled[:,1] +
0.15 * scaled[:,2] +
0.10 * scaled[:,3] +
0.10 * scaled[:,4]
)

```

---

# **4️⃣ “유망 / 주의 / 성숙” 3단계 분류**

```python
defclassify(score):
if score >=1.0:
return"🔥 다음 분기 유망"
elif score >=0:
return"🟡 관찰 필요"
else:
return"⚠ 성숙/하락"

```

```python
df["prediction"] = df["trend_score"].apply(classify)

```

---

# **5️⃣ PDRN·저자극 같은 키워드에 실제로 적용하면**

### **예시 패턴**

| **키워드** | **상태** |
| --- | --- |
| PDRN | 🟡 → 🔥 (SKU 먼저 증가) |
| 테스트 | 🔥 (리뷰 가속 강함) |
| 민감 | 🔥 → 🟡 (성숙 전환) |
| 클리닉 | 🟡 (카테고리 확산 대기) |
| 성분 | 🟡 (브랜드 다양성 높음) |

👉 **이 결과가 바로 기획 판단 근거**

---

# **6️⃣ 최종 결과물 형태 (엑셀 / 대시보드)**

엑셀 자동 생성 시 포함 컬럼:

- 키워드
- SKU 성장률
- 리뷰 성장률
- 리뷰 가속도
- 카테고리 확산 지수
- Trend Score
- 다음 분기 예측 결과

👉 **“왜 유망한지” 설명 가능한 예측**

---

# **7️⃣ 이 모델의 강점 (중요)**

✔ 단순 유행 추종 아님

✔ 브랜드·상품 기획 타이밍 판단 가능

✔ 올리브영 → 아마존 → 글로벌 확장 가능

✔ 분기별 자동 재학습 가능

---

# **🔚 한 줄 결론**

> 다음 분기 유망 키워드는“지금 잘 팔리는 키워드”가 아니라“성장 속도가 가속되는 키워드”다.
>

6. 키워드기반 추천/자동기획서 생성
# **「이 키워드로 어떤 제품을 만들어야 하는가」 추천 엔진**

## **1-1. 기본 원칙 (중요)**

유망 키워드 ≠ 아무 제품

→ **키워드마다 “성공 확률이 높은 제품 포맷”이 이미 정해져 있음**

그래서 추천은 항상 아래 4가지를 동시에 결정해야 함:

```
① 제형
② 핵심 성분 조합
③ 사용 타이밍
④ 차별화 포인트

```

---

## **1-2. 키워드별 제품 추천 매트릭스**

### **🔥 키워드: PDRN**

**추천 제품**

- 저자극 재생 세럼
- 시술 후 진정 앰플

**권장 설계**

- 제형: 워터-세럼 또는 젤 앰플
- 성분: PDRN + 판테놀 + 병풀
- 타이밍: 밤 집중 케어 / 시술 후
- 차별화: “피부과 시술 다음 날용”

**❌ 피해야 할 것**

- 고농축 크림
- 레티놀과 직접 결합

---

### **🔥 키워드: 테스트 / 임상**

**추천 제품**

- 임상 수치 강조 장벽 크림
- 테스트 완료 수분 세럼

**권장 설계**

- 제형: 크림 or 에센스
- 성분: 세라마이드 + 판테놀
- 타이밍: 아침·저녁 데일리
- 차별화: 수치(%) 명시

**❌ 피해야 할 것**

- 추상적 카피
- 감성 중심 브랜딩

---

### **🔥 키워드: 민감 / 저자극**

**추천 제품**

- 응급 진정 앰플
- 무자극 장벽 크림

**권장 설계**

- 제형: 가벼운 크림 / 젤
- 성분: 병풀, 알란토인, 베타글루칸
- 타이밍: 세안 직후
- 차별화: “따가움 0단계”

---

### **🔥 키워드: 성분**

**추천 제품**

- 단일 성분 세럼
- 성분 농도 공개 앰플

**권장 설계**

- 제형: 단순 수분 세럼
- 성분: 1~2개 핵심 성분
- 타이밍: 레이어링용
- 차별화: 전성분 10개 이하

---

### **🔥 키워드: 클리닉**

**추천 제품**

- 홈클리닉 집중 앰플
- 주 2회 리페어 마스크

**권장 설계**

- 제형: 고기능 앰플
- 성분: PDRN / 펩타이드
- 타이밍: 주기적 사용
- 차별화: “관리 루틴 제시”

---

## **1-3. 자동 추천 로직 (요약)**

```
키워드
 → 소비자 불안 포인트
 → 가장 빠르게 체감되는 제형
 → 실패 위험이 낮은 사용 상황

```

이 구조만 지키면 **기획 실패 확률이 급감**함.

---

# **2️⃣ 🤖 자동 기획 문장 생성 (AI 기획자)**

이제 위 추천을 **사람이 쓴 것처럼 자동 문장화**함.

---

## **2-1. 기획 문장 템플릿 (범용)**

```
[시장 배경]
최근 올리브영 내 ‘{키워드}’ 키워드는
분기 대비 {리뷰 성장률}%의 높은 성장률을 보이며,
소비자 관심이 빠르게 확대되고 있다.

[문제 인식]
기존 제품들은 {기존 한계}로 인해
민감 소비자의 반복 사용에 제약이 있다.

[제품 제안]
이에 {핵심 성분}을 중심으로 한
{제형} 타입의 {제품명}을 제안한다.

[차별화 포인트]
본 제품은 {사용 타이밍}에 최적화되어 있으며,
{구체적 차별점}을 통해
기존 제품 대비 체감 효능을 강화한다.

```

---

## **2-2. 예시 ① PDRN**

```
최근 올리브영 내 ‘PDRN’ 키워드는
분기 대비 리뷰 성장률이 급증하며
재생·회복 중심의 수요가 빠르게 확대되고 있다.

기존 PDRN 제품은 제형이 무겁거나
일상 사용이 어려운 한계를 보였다.

이에 PDRN과 판테놀을 조합한
가벼운 젤 타입의 재생 세럼을 제안한다.

본 제품은 시술 후 또는 야간 케어에 적합하며,
자극 없이 회복 체감을 제공하는 점에서
차별화된 경쟁력을 가진다.

```

---

## **2-3. 예시 ② 민감 / 저자극**

```
‘저자극’ 키워드는
민감 피부 인구 증가와 함께
지속적인 리뷰 성장세를 보이고 있다.

기존 저자극 제품은
효능 체감이 약하다는 인식이 존재한다.

이에 병풀과 베타글루칸을 중심으로 한
즉각 진정형 앰플을 기획한다.

세안 직후 사용 시 따가움 완화에 초점을 두어
응급 진정 제품으로 포지셔닝한다.

```

---

## **2-4. 자동화 버전 (의사 코드)**

```python
defgenerate_plan(keyword, growth, product):
return f"""
최근 '{keyword}' 키워드는 분기 대비{growth}% 성장하였다.
이에{product} 형태의 신제품을 제안한다.
"""

```

---

# **✅ 최종 요약**

### **1️⃣ 제품 추천**

- 키워드 → 실패 확률 낮은 **제품 포맷** 제안
- 제형·성분·타이밍이 이미 정해져 있음

### **2️⃣ 자동 기획 문장**

- 시장 분석 → 문제 정의 → 제품 제안 → 차별화
- **보고서 / 제안서 / 내부 기획안에 바로 사용 가능**