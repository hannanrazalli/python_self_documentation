import pandas as pd

# 1. Buat data transaksi kotor (raw_transactions.csv)
raw_tx = pd.DataFrame(
    {
        "txn_id": ["T001", "T002", "T002", "T003", "T004", "T005", "T006", None],
        "state": [
            "Selangor",
            "Selangor",
            "Selangor",
            "Selangor",
            "Selangor",
            "Selangor",
            "Perak",
            "Selangor",
        ],
        "district": [
            "Petaling",
            "Petaling",
            "Petaling",
            "K. Selangor",
            "Klang",
            "Petaling",
            "Bandar Baharu",
            "Sepang",
        ],
        "property_type": [
            "Condo",
            "Condo",
            "Condo",
            "Terrace",
            "Terrace",
            "Condo",
            "Terrace",
            "Condo",
        ],
        "built_up_sqm": [95, 110, 110, 140, 0, 4200, 120, None],
        "price_rm": [
            "RM 550,000",
            "RM 620,000",
            "RM 620,000",
            "RM 480,000",
            "RM 510,000",
            "RM 38,000,000",
            "RM 320,000",
            "RM 490,000",
        ],
        "txn_date": [
            "2025-07-15",
            "2025-08-01",
            "2025-08-01",
            "2025-08-10",
            "2025-09-05",
            "2025-09-12",
            "2025-09-20",
            "2029-01-01",
        ],
        "source_batch": [1, 1, 2, 1, 1, 1, 1, 1],
        "remarks": [
            "normal",
            "normal",
            "revised batch",
            "normal",
            "missing sqm",
            "en bloc 40 units",
            "normal",
            "future date error",
        ],
    }
)
raw_tx.to_csv("raw_transactions.csv", index=False)

# 2. Buat jadual rujukan daerah bermasalah (districts_lookup.csv)
# Perangkap: "Bandar Baharu" muncul 2 kali (duplicate key), "Kuala Selangor" dieja penuh (tak sama dgn "K. Selangor")
districts = pd.DataFrame(
    {
        "district": [
            "Petaling",
            "Kuala Selangor",
            "Klang",
            "Sepang",
            "Bandar Baharu",
            "Bandar Baharu",
        ],
        "state": ["Selangor", "Selangor", "Selangor", "Selangor", "Perak", "Kedah"],
        "region_code": ["SEL-01", "SEL-02", "SEL-03", "SEL-04", "PRK-09", "KDH-11"],
    }
)
districts.to_csv("districts_lookup.csv", index=False)
