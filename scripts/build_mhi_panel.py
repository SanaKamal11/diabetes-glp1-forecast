from pathlib import Path
import pandas as pd

BASE = Path(".")
DATA_DIR = BASE / "Diabetes_Data" / "mhi_raw"
OUTPUT_DIR = BASE / "outputs" / "clean"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

files = {
    2018: DATA_DIR / "MHI 18.csv",
    2019: DATA_DIR / "MHI 19.csv",
    2020: DATA_DIR / "MHI 20.csv",
    2021: DATA_DIR / "MHI 21.csv",
    2022: DATA_DIR / "MHI 22.csv",
}

all_dfs = []

for year, path in files.items():
    print(f"Reading {path} ...")
    df = pd.read_csv(path, skiprows=2)

    print("Columns:", df.columns.tolist())

    income_col = None
    for c in df.columns:
        if "Median Household Income" in c:
            income_col = c
            break

    if income_col is None:
        raise ValueError(f"Could not find income column in {path}")

    df = df[["County_FIPS", "County", "State", income_col]].copy()
    df = df.rename(columns={income_col: "median_household_income"})

    df["County_FIPS"] = df["County_FIPS"].astype(str).str.zfill(5)
    df["median_household_income"] = pd.to_numeric(
        df["median_household_income"].replace("No Data", pd.NA),
        errors="coerce"
    )
    df["year"] = year

    all_dfs.append(df)

mhi_panel = pd.concat(all_dfs, ignore_index=True)

print("\nCombined shape:", mhi_panel.shape)
print(mhi_panel.head())
print("\nMissing income values:", mhi_panel["median_household_income"].isna().sum())

mhi_panel.to_csv(OUTPUT_DIR / "mhi_county_panel_2018_2022.csv", index=False)
print("\nSaved county panel to outputs/clean/mhi_county_panel_2018_2022.csv")

state_mhi = (
    mhi_panel
    .groupby(["State", "year"], as_index=False)["median_household_income"]
    .mean()
    .rename(columns={"State": "state"})
)

state_mhi.to_csv(OUTPUT_DIR / "mhi_state_panel_2018_2022.csv", index=False)
print("Saved state panel to outputs/clean/mhi_state_panel_2018_2022.csv")
print(state_mhi.head())