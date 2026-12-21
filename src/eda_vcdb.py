
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# =====================================
# 1. DOC DATASET VCDB DA XU LY
# =====================================

# Tim file CSV trong thu muc project
project_dir = Path(__file__).resolve().parent.parent
csv_file = project_dir / "vcdb_prepared.csv"

# Neu CSV nam o thu muc cha ben ngoai
if not csv_file.exists():
    csv_file = project_dir.parent / "vcdb_prepared.csv"

if not csv_file.exists():
    print("Khong tim thay file vcdb_prepared.csv")
    print("Hay kiem tra lai duong dan!")
    raise SystemExit(1)

df = pd.read_csv(csv_file, low_memory=False)

print("===== THONG TIN DATASET =====")
print("So ban ghi:", len(df))
print("So thuoc tinh:", len(df.columns))

# =====================================
# 2. HIEN THI CAC THUOC TINH
# =====================================

print("\n===== DANH SACH THUOC TINH =====")

for col in df.columns:
    print(col)

# =====================================
# 3. KIEM TRA DU LIEU THIEU
# =====================================

missing_count = df.isnull().sum()
missing_percent = df.isnull().mean() * 100

missing_df = pd.DataFrame({
    "Missing_Count": missing_count,
    "Missing_Percent": missing_percent
})

missing_df = missing_df.sort_values(
    by="Missing_Percent",
    ascending=False
)

print("\n===== TOP 20 THUOC TINH THIEU =====")
print(missing_df.head(20))

# =====================================
# 4. TIM THUOC TINH LIEN QUAN
# =====================================

keywords = [
    "year",
    "industry",
    "action",
    "impact",
    "loss",
    "amount",
    "cost",
    "victim"
]

selected_columns = [
    col for col in df.columns
    if any(word in col.lower() for word in keywords)
]

print("\n===== THUOC TINH LIEN QUAN =====")

for col in selected_columns:
    print(col)

# =====================================
# 5. TAO THU MUC KET QUA
# =====================================

output_dir = project_dir / "outputs"
output_dir.mkdir(exist_ok=True)

# Luu thong ke du lieu thieu
missing_df.to_csv(
    output_dir / "missing_values.csv",
    encoding="utf-8-sig"
)

# Luu danh sach thuoc tinh lien quan
pd.DataFrame({
    "Column": selected_columns
}).to_csv(
    output_dir / "relevant_columns.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# 6. VE BIEU DO DU LIEU THIEU
# =====================================

top_missing = missing_df.head(15)

plt.figure(figsize=(11, 6))

plt.barh(
    top_missing.index,
    top_missing["Missing_Percent"]
)

plt.xlabel("Missing Data (%)")
plt.ylabel("Columns")
plt.title("Top 15 Columns With Missing Values")

plt.gca().invert_yaxis()
plt.tight_layout()

# Luu bieu do
plt.savefig(
    output_dir / "missing_values.png",
    dpi=200
)

plt.show()

print("\n===== HOAN THANH EDA =====")
print("Da luu ket qua vao thu muc outputs")


# =====================================
# 7. PHAN TICH THUOC TINH KINH TE
# =====================================

print("\n===== CAC COT LIEN QUAN KINH TE =====")

keywords_economic = [
    "loss",
    "cost",
    "impact",
    "amount",
    "financial",
    "asset",
    "timeline"
]

economic_columns = [
    col for col in df.columns
    if any(word in col.lower() for word in keywords_economic)
]

for col in economic_columns:
    non_null = df[col].notna().sum()
    print(f"{col}: {non_null} gia tri khong thieu")

# Luu thong tin
economic_info = pd.DataFrame({
    "Column": economic_columns,
    "Non_Null_Count": [
        df[col].notna().sum()
        for col in economic_columns
    ]
})

economic_info.to_csv(
    output_dir / "economic_columns.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nDa luu economic_columns.csv")
