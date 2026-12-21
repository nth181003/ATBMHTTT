
import pandas as pd
from pathlib import Path

# Xac dinh thu muc project
project_dir = Path(__file__).resolve().parent.parent

# Tim dataset
csv_file = project_dir / "vcdb_prepared.csv"

if not csv_file.exists():
    csv_file = project_dir.parent / "vcdb_prepared.csv"

df = pd.read_csv(csv_file, low_memory=False)

print("===== CHUAN BI DU LIEU THIET HAI =====")
print("Tong ban ghi ban dau:", len(df))

# Chi lay nhung cot can thiet
columns = [
    "incident_id",
    "timeline.incident.year",
    "impact.overall_amount",
    "impact.iso_currency_code"
]

loss_df = df[columns].copy()

# Chuyen so tien sang kieu so
loss_df["impact.overall_amount"] = pd.to_numeric(
    loss_df["impact.overall_amount"],
    errors="coerce"
)

# Chi lay ban ghi USD co so tien duong
loss_df = loss_df[
    (loss_df["impact.iso_currency_code"] == "USD") &
    (loss_df["impact.overall_amount"] > 0)
].copy()

print("So ban ghi USD hop le:", len(loss_df))

# Thong ke phan bo thiet hai
print("\n===== THONG KE THIET HAI USD =====")

if not loss_df.empty:
    print(
        loss_df["impact.overall_amount"].describe(
            percentiles=[0.25, 0.5, 0.75, 0.9, 0.95, 0.99]
        )
    )

    print("\n5 su co co thiet hai cao nhat:")
    print(
        loss_df.nlargest(
            5, "impact.overall_amount"
        )[[
            "incident_id",
            "timeline.incident.year",
            "impact.overall_amount"
        ]]
    )

    # Luu tap du lieu USD
    output_dir = project_dir / "data"
    output_dir.mkdir(exist_ok=True)

    loss_df.to_csv(
        output_dir / "loss_usd.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nDa luu data/loss_usd.csv")
else:
    print("Khong tim thay ban ghi USD hop le.")

print("\nHOAN THANH!")
