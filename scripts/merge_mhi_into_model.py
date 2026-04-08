from pathlib import Path
import pandas as pd

BASE = Path(".")
model_path = BASE / "outputs" / "model_state_year_diabetes_glp1_UPDATED.csv"
mhi_path = BASE / "outputs" / "clean" / "mhi_state_panel_2018_2022.csv"
out_path = BASE / "outputs" / "model_state_year_diabetes_glp1_income.csv"

model_df = pd.read_csv(model_path)
mhi = pd.read_csv(mhi_path)

print("Model columns:", model_df.columns.tolist())
print("MHI columns:", mhi.columns.tolist())

model_df["state"] = model_df["state"].astype(str).str.strip()
mhi["state"] = mhi["state"].astype(str).str.strip()

merged = model_df.merge(
    mhi,
    on=["state", "year"],
    how="left"
)

print("Merged shape:", merged.shape)
print("Missing income values:", merged["median_household_income"].isna().sum())
print(merged[["state", "year", "median_household_income"]].head(20))

merged.to_csv(out_path, index=False)
print(f"Saved merged file to {out_path}")