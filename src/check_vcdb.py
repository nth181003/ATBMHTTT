
import json
from pathlib import Path
import pandas as pd

# Duong dan dataset VCDB
folder = Path(r"C:\Users\Admin\Downloads\VCDB-master")

# Tim tat ca file JSON
files = list(folder.rglob("*.json"))

print("So file JSON tim thay:", len(files))

records = []
errors = []
skipped = 0

# Doc tung file JSON
for file in files:
    try:
        with open(file, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        # Chi lay ban ghi su co co incident_id
        if isinstance(data, dict) and data.get("incident_id"):
            records.append(data)
        else:
            skipped += 1

    except (OSError, UnicodeError, json.JSONDecodeError) as e:
        errors.append({
            "file": str(file),
            "error": str(e)
        })

# Chuyen du lieu thanh DataFrame
df = pd.json_normalize(records)

print("\n===== KET QUA DOC DATASET =====")
print("Tong file JSON:", len(files))
print("So ban ghi hop le:", len(df))
print("So file loi:", len(errors))
print("So file khong phai ban ghi su co:", skipped)

if not df.empty:
    print("So thuoc tinh:", len(df.columns))

    # Loai bo ban ghi trung incident_id
    before = len(df)
    df = df.drop_duplicates(subset=["incident_id"])
    print("So ban ghi trung:", before - len(df))
    print("So ban ghi sau lam sach:", len(df))

    # Luu dataset
    df.to_csv("vcdb_prepared.csv", index=False)

    print("\nDa luu file vcdb_prepared.csv")

# Luu danh sach file bi loi
if errors:
    pd.DataFrame(errors).to_csv(
        "vcdb_errors.csv",
        index=False
    )
    print("Da luu danh sach loi vao vcdb_errors.csv")

print("\nHOAN THANH!")
