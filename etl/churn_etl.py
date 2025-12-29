import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = PROJECT_ROOT / "data" / "raw" / "customer_churn_raw.csv"
OUT_ANALYTICS = PROJECT_ROOT / "data" / "processed" / "churn_analytics.csv"
OUT_KPI = PROJECT_ROOT / "data" / "processed" / "kpi_summary.csv"

def add_tenure_bucket(df: pd.DataFrame) -> pd.DataFrame:
    bins = [-1, 6, 12, 24, 48, 72]
    labels = ["0-6", "7-12", "13-24", "25-48", "49-72"]
    df["tenure_bucket"] = pd.cut(df["tenure"], bins=bins, labels=labels)
    return df

def add_value_segment(df: pd.DataFrame) -> pd.DataFrame:
    # Simple, explainable segmentation by MonthlyCharges quartiles
    q1 = df["MonthlyCharges"].quantile(0.25)
    q3 = df["MonthlyCharges"].quantile(0.75)

    def seg(x):
        if x >= q3:
            return "High Value"
        if x <= q1:
            return "Low Value"
        return "Mid Value"

    df["value_segment"] = df["MonthlyCharges"].apply(seg)
    return df

def build_kpi_summary(df: pd.DataFrame) -> pd.DataFrame:
    churn_rate = df["churn_flag"].mean()
    arpu = df["MonthlyCharges"].mean()

    # Revenue at risk: monthly charges of churned customers
    revenue_at_risk = df.loc[df["churn_flag"] == 1, "MonthlyCharges"].sum()

    kpis = [
        ("customer_count", int(df.shape[0])),
        ("churn_rate", round(float(churn_rate), 4)),
        ("arpu_monthly", round(float(arpu), 2)),
        ("revenue_at_risk_monthly", round(float(revenue_at_risk), 2)),
        ("missing_total_charges", int(df["TotalCharges"].isna().sum())),
    ]
    return pd.DataFrame(kpis, columns=["metric", "value"])

def main():
    print(f"Reading: {RAW_PATH}")
    df = pd.read_csv(RAW_PATH)

    # --- Type cleaning ---
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["MonthlyCharges"] = pd.to_numeric(df["MonthlyCharges"], errors="coerce")
    df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce")

    # --- Missing handling ---
    # TotalCharges has some blanks; keep as NaN (transparent), but you could impute if desired

    # --- churn flag ---
    df["churn_flag"] = (df["Churn"].str.strip().str.lower() == "yes").astype(int)

    # --- Senior feature columns ---
    df = add_tenure_bucket(df)
    df = add_value_segment(df)

    # Revenue at risk per customer (monthly view)
    df["revenue_at_risk"] = df["MonthlyCharges"] * df["churn_flag"]

    # --- Save outputs ---
    OUT_ANALYTICS.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_ANALYTICS, index=False)

    kpi_df = build_kpi_summary(df)
    kpi_df.to_csv(OUT_KPI, index=False)

    # --- Checks ---
    print("\n--- CHECKS ---")
    print("Rows, Cols:", df.shape)
    print("Churn rate:", round(df["churn_flag"].mean(), 4))
    print("Saved analytics:", OUT_ANALYTICS)
    print("Saved KPI summary:", OUT_KPI)

if __name__ == "__main__":
    main()
