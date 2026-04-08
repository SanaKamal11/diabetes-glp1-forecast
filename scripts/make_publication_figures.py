from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(".")
OUTPUTS = BASE / "outputs"
FIGURES = OUTPUTS / "figures"
TABLES = OUTPUTS / "tables"

FIGURES.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)

forecast_path = OUTPUTS / "forecast_state_2022_2035_with_covariates.csv"
model_path = OUTPUTS / "model_state_year_diabetes_glp1_income.csv"
reductions_path = OUTPUTS / "state_reductions_2035.csv"

print("Loading files...")

forecast = pd.read_csv(forecast_path)
model_df = pd.read_csv(model_path)
reductions = pd.read_csv(reductions_path)

print("Forecast columns:", forecast.columns.tolist())
print("Model columns:", model_df.columns.tolist())
print("Reductions columns:", reductions.columns.tolist())

FORECAST_STATE_COL = "State"
FORECAST_YEAR_COL = "year"
FORECAST_SCENARIO_COL = "scenario"
FORECAST_VALUE_COL = "diabetes_forecast"

MODEL_STATE_COL = "state"
MODEL_YEAR_COL = "year"
MODEL_DIABETES_COL = "diabetes_pct"
MODEL_REGION_COL = "region"
MODEL_GLP1_CLAIMS_COL = "glp1_tot_clms"
MODEL_GLP1_COST_COL = "glp1_tot_cost"
MODEL_INCOME_COL = "median_household_income"

# Figure 1: National forecast
if all(col in forecast.columns for col in [FORECAST_YEAR_COL, FORECAST_SCENARIO_COL, FORECAST_VALUE_COL]):
    national = forecast.groupby([FORECAST_YEAR_COL, FORECAST_SCENARIO_COL], as_index=False)[FORECAST_VALUE_COL].mean()

    plt.figure(figsize=(9, 6))
    for scen in national[FORECAST_SCENARIO_COL].dropna().unique():
        tmp = national[national[FORECAST_SCENARIO_COL] == scen]
        plt.plot(tmp[FORECAST_YEAR_COL], tmp[FORECAST_VALUE_COL], marker="o", label=scen)

    plt.title("Projected U.S. Diabetes Prevalence Under GLP-1 Adoption Scenarios")
    plt.xlabel("Year")
    plt.ylabel("Forecasted Diabetes Prevalence")
    plt.legend(title="Scenario")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure1_national_forecast.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure1_national_forecast.png")

# Figure 2: Top 10 state reductions
state_col = None
reduction_col = None
for c in reductions.columns:
    if c.lower() == "state":
        state_col = c
    if "reduction" in c.lower():
        reduction_col = c

if state_col is not None and reduction_col is not None:
    top10 = reductions.sort_values(reduction_col, ascending=False).head(10)

    plt.figure(figsize=(10, 6))
    plt.barh(top10[state_col], top10[reduction_col])
    plt.gca().invert_yaxis()
    plt.title("Top 10 States: Projected Diabetes Reduction by 2035")
    plt.xlabel("Projected Reduction")
    plt.ylabel("State")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure2_top10_state_reductions_2035.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure2_top10_state_reductions_2035.png")

    top10.to_csv(TABLES / "top10_state_reductions_2035.csv", index=False)
    print("Saved top10_state_reductions_2035.csv")

# Figure 3: Diabetes over time
if all(col in model_df.columns for col in [MODEL_YEAR_COL, MODEL_DIABETES_COL]):
    yearly_diabetes = model_df.groupby(MODEL_YEAR_COL, as_index=False)[MODEL_DIABETES_COL].mean()

    plt.figure(figsize=(9, 6))
    plt.plot(yearly_diabetes[MODEL_YEAR_COL], yearly_diabetes[MODEL_DIABETES_COL], marker="o")
    plt.title("Average State Diabetes Prevalence Over Time")
    plt.xlabel("Year")
    plt.ylabel("Diabetes Prevalence")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure3_diabetes_over_time.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure3_diabetes_over_time.png")

# Figure 4: GLP-1 claims over time
if all(col in model_df.columns for col in [MODEL_YEAR_COL, MODEL_GLP1_CLAIMS_COL]):
    yearly_claims = model_df.groupby(MODEL_YEAR_COL, as_index=False)[MODEL_GLP1_CLAIMS_COL].mean()

    plt.figure(figsize=(9, 6))
    plt.plot(yearly_claims[MODEL_YEAR_COL], yearly_claims[MODEL_GLP1_CLAIMS_COL], marker="o")
    plt.title("Average GLP-1 Claims Over Time")
    plt.xlabel("Year")
    plt.ylabel("Average GLP-1 Claims")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure4_glp1_claims_over_time.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure4_glp1_claims_over_time.png")

# Figure 5: GLP-1 cost over time
if all(col in model_df.columns for col in [MODEL_YEAR_COL, MODEL_GLP1_COST_COL]):
    yearly_cost = model_df.groupby(MODEL_YEAR_COL, as_index=False)[MODEL_GLP1_COST_COL].mean()

    plt.figure(figsize=(9, 6))
    plt.plot(yearly_cost[MODEL_YEAR_COL], yearly_cost[MODEL_GLP1_COST_COL], marker="o")
    plt.title("Average GLP-1 Cost Over Time")
    plt.xlabel("Year")
    plt.ylabel("Average GLP-1 Cost")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure5_glp1_cost_over_time.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure5_glp1_cost_over_time.png")

# Figure 6: GLP-1 claims vs diabetes
if all(col in model_df.columns for col in [MODEL_DIABETES_COL, MODEL_GLP1_CLAIMS_COL, MODEL_YEAR_COL]):
    latest_year = model_df[MODEL_YEAR_COL].max()
    latest = model_df[model_df[MODEL_YEAR_COL] == latest_year].copy()

    plt.figure(figsize=(8, 6))
    plt.scatter(latest[MODEL_GLP1_CLAIMS_COL], latest[MODEL_DIABETES_COL])
    plt.title(f"GLP-1 Claims vs Diabetes Prevalence ({latest_year})")
    plt.xlabel("GLP-1 Claims")
    plt.ylabel("Diabetes Prevalence")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure6_glp1_claims_vs_diabetes.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure6_glp1_claims_vs_diabetes.png")

# Figure 7: Income vs diabetes (latest year with income)
income_df = model_df.dropna(subset=[MODEL_INCOME_COL]).copy()
if not income_df.empty:
    latest_income_year = income_df[MODEL_YEAR_COL].max()
    latest = income_df[income_df[MODEL_YEAR_COL] == latest_income_year].copy()

    plt.figure(figsize=(8, 6))
    plt.scatter(latest[MODEL_INCOME_COL], latest[MODEL_DIABETES_COL])
    plt.title(f"Income vs Diabetes Prevalence ({latest_income_year})")
    plt.xlabel("Median Household Income")
    plt.ylabel("Diabetes Prevalence")
    plt.tight_layout()
    plt.savefig(FIGURES / "figure7_income_vs_diabetes.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Saved figure7_income_vs_diabetes.png")

# Figure 8: Income vs projected benefit
if not income_df.empty:
    year_2035 = forecast[forecast[FORECAST_YEAR_COL] == 2035].copy()

    if not year_2035.empty:
        wide = year_2035.pivot(index=FORECAST_STATE_COL, columns=FORECAST_SCENARIO_COL, values=FORECAST_VALUE_COL).reset_index()

        if "low" in wide.columns and "high" in wide.columns:
            wide["reduction_high_vs_low"] = wide["low"] - wide["high"]
            wide = wide.rename(columns={FORECAST_STATE_COL: MODEL_STATE_COL})

            latest_income_year = income_df[MODEL_YEAR_COL].max()
            income_latest = income_df[income_df[MODEL_YEAR_COL] == latest_income_year][[MODEL_STATE_COL, MODEL_INCOME_COL]].drop_duplicates()

            plot_df = wide.merge(income_latest, on=MODEL_STATE_COL, how="left")

            plt.figure(figsize=(8, 6))
            plt.scatter(plot_df[MODEL_INCOME_COL], plot_df["reduction_high_vs_low"])
            plt.title("Income and Projected GLP-1 Benefit (2035 Reduction)")
            plt.xlabel("Median Household Income")
            plt.ylabel("Projected Reduction: Low - High Scenario")
            plt.tight_layout()
            plt.savefig(FIGURES / "figure8_income_vs_projected_benefit.png", dpi=300, bbox_inches="tight")
            plt.close()
            print("Saved figure8_income_vs_projected_benefit.png")

print("Done.")