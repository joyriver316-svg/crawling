from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from crawler.saver import get_connection
from analysis.predictor import run_prediction_pipeline
from analysis.advisor import run_advisor
from analysis.pdrn_analyzer import generate_pdrn_report
import pandas as pd

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development convenience
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Oliveyoung Analysis API"}

@app.get("/api/trend")
def get_trend_prediction():
    conn = get_connection()
    try:
        # run_prediction_pipeline returns a DataFrame
        df_trend = run_prediction_pipeline(conn)
        
        # Convert NaN to None for JSON serialization
        df_trend = df_trend.where(pd.notnull(df_trend), None)
        
        return df_trend.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()

@app.get("/api/advisor")
def get_product_advisor():
    conn = get_connection()
    try:
        # We need the trend data first to feed into advisor
        df_trend = run_prediction_pipeline(conn)
        proposals = run_advisor(df_trend)
        return proposals
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()

@app.get("/api/pdrn")
def get_pdrn_report():
    conn = get_connection()
    try:
        df_pdrn = generate_pdrn_report(conn)
        
        # Convert NaN to None
        df_pdrn = df_pdrn.where(pd.notnull(df_pdrn), None)
        
        return df_pdrn.to_dict(orient="records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
