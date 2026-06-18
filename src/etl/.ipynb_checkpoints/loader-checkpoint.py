print("Loader Started")
import pandas as pd
from pathlib import Path

from normaliser import normalize_ticker, normalize_year


BASE_DIR = Path("/Users/chitranjansahu/nifty100_project/data")

CORE_FILES = {
    "analysis": "analysis.xlsx",
    "companies": "companies.xlsx",
    "profitandloss": "profitandloss.xlsx",
    "balancesheet": "balancesheet.xlsx",
    "cashflow": "cashflow.xlsx",
    "documents": "documents.xlsx",
    "prosandcons": "prosandcons.xlsx"
}

SUPPORTING_FILES = {
    "financial_ratios":
    "Supporting Data Set/financial_ratios.xlsx",

    "market_cap":
    "Supporting Data Set/market_cap.xlsx",

    "peer_groups":
    "Supporting Data Set/peer_groups.xlsx",

    "sectors":
    "Supporting Data Set/sectors.xlsx",

    "stock_price":
    "Supporting Data Set/stock_prices.xlsx"
}
def load_core_dataset(file_name):

    path = BASE_DIR / file_name

    df = pd.read_excel(
        path,
        header=1
    )

    if "company_id" in df.columns:
        df["company_id"] = (
            df["company_id"]
            .apply(normalize_ticker)
        )

    if "year" in df.columns:
        df["year"] = (
            df["year"]
            .apply(normalize_year)
        )

    return df

def load_supporting_dataset(file_name):

    path = BASE_DIR / file_name

    df = pd.read_excel(
        path,
        header=0
    )

    if "company_id" in df.columns:
        df["company_id"] = (
            df["company_id"]
            .apply(normalize_ticker)
        )

    return df
def load_all_datasets():

    datasets = {}

    print("\nLoading Core Datasets...\n")

    for name, file in CORE_FILES.items():

        try:
            datasets[name] = load_core_dataset(file)

            print(
                f"{name} loaded "
                f"{datasets[name].shape}"
            )

        except Exception as e:

            print(
                f"Error loading {name}: {e}"
            )

    print("\nLoading Supporting Datasets...\n")

    for name, file in SUPPORTING_FILES.items():

        try:
            datasets[name] = load_supporting_dataset(file)

            print(
                f"{name} loaded "
                f"{datasets[name].shape}"
            )

        except Exception as e:

            print(
                f"Error loading {name}: {e}"
            )

    return datasets

if __name__ == "__main__":

    data = load_all_datasets()

    print("\nAll files loaded successfully.\n")

    for name, df in data.items():

        print(
            f"{name:<20} "
            f"Rows={df.shape[0]} "
            f"Cols={df.shape[1]}"
        )
        