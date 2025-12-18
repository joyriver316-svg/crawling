import pandas as pd
from crawler.saver import get_connection
from analysis.predictor import run_prediction_pipeline
from analysis.advisor import run_advisor
from analysis.pdrn_analyzer import generate_pdrn_report

def main():
    print("=== Starting Analysis Pipeline ===")
    conn = get_connection()
    if not conn:
        print("DB Connection failed. Running with internal mocks where possible.")
    
    # 1. Trend Prediction
    print("\n[1] Running Trend Prediction Model...")
    df_trend = run_prediction_pipeline(conn)
    print(">> Prediction Results:")
    print(df_trend[["keyword", "trend_score", "prediction"]])
    
    # 2. Product Advisor
    print("\n[2] Generating Product Proposals...")
    proposals = run_advisor(df_trend)
    for p in proposals:
        print(f"\n>> Proposal for '{p['keyword']}':")
        print(p['proposal'])
        
    # 3. PDRN Report
    print("\n[3] Generating PDRN Consumer Report...")
    df_pdrn = generate_pdrn_report(conn)
    print(">> PDRN Sentiment Analysis:")
    print(df_pdrn)
    
    # Optional: Save to Excel as per Readme
    with pd.ExcelWriter("oliveyoung_analysis_report.xlsx") as writer:
        df_trend.to_excel(writer, sheet_name="키워드_성장_예측")
        df_pdrn.to_excel(writer, sheet_name="PDRN_소비자_반응")
    
    print("\n=== Analysis Complete. Report saved to 'oliveyoung_analysis_report.xlsx' ===")
    
    if conn:
        conn.close()

if __name__ == "__main__":
    main()
