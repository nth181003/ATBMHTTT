
import pandas as pd
from pathlib import Path

# Xac dinh thu muc project
project_dir = Path(__file__).resolve().parent.parent

# Tim dataset
csv_file = project_dir / "vcdb_prepared.csv"

if not csv_file.exists():
    csv_file = project_dir.parent / "vcdb_prepared.csv"

df = pd.read_csv(csv_file, low_memory=False)

print("===== KIEM TRA DU LIEU THIET HAI =====")

columns = [
    "impact.loss",
    "impact.overall_amount",
    "impact.iso_currency_code",
    "impact.overall_rating"
]

for col in columns:
    if col in df.columns:
        print("\nTHUOC TINH:", col)
        print("So gia tri:", df[col].notna().sum())

        print("10 gia tri dau:")
        print(df[col].dropna().head(10).to_string(index=False))

        print("Kieu du lieu:", df[col].dtype)

# Kiem tra cot so tien
if "impact.overall_amount" in df.columns:
    amount = pd.to_numeric(
        df["impact.overall_amount"],
        errors="coerce"
    )

    print("\n===== THONG KE SO TIEN =====")
    print("Gia tri so hop le:", amount.notna().sum())
    print("Gia tri am:", (amount < 0).sum())
    print("Gia tri bang 0:", (amount == 0).sum())
    print(amount.describe())

# Kiem tra tien te
if "impact.iso_currency_code" in df.columns:
    print("\n===== CAC LOAI TIEN TE =====")
    print(
        df["impact.iso_currency_code"]
        .value_counts()
        .head(15)
    )

print("\nHOAN THANH KIEM TRA!")
