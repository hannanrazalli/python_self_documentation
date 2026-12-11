import pandas as pd

# 1. Data transaksi mentah
raw_data = pd.DataFrame(
    {
        "txn_id": [
            "T001",
            "T002",
            "T002",
            "T003",
            "T004",
            "T005",
            "T006",
            "T007",
            "T008",
            "T009",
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
            "2025-09-25",
            "2025-09-28",
        ],
        "district": [
            "Petaling",
            "Petaling",
            "Petaling",
            "Hulu Langat",
            "Klang",
            "Kuala Selangor ",
            "kuala selangor",
            "Gombak",
            "Petaling",
            "Sepang",
        ],
        "property_type": [
            "Condo",
            "Terrace",
            "Terrace",
            "Condo",
            "Semi-D",
            "Terrace",
            "Condo",
            "Condo",
            "Condo",
            "Terrace",
        ],
        "price_rm": [
            "RM 550,000",
            "RM 720,000",
            "RM 720,000",
            "RM 410,000",
            "RM 950,000",
            "RM 320,000",
            "RM 280,000",
            "RM 500,000",
            "RM 12,500,000",
            "RM 0",
        ],
        "built_up_sqm": [95, 160, 160, 85, 220, 140, 80, 90, 850, 130],
        "remarks": [
            "Normal sale",
            "Subsale",
            "Subsale",
            "Normal sale",
            "Subsale",
            "Normal sale",
            "Normal sale",
            "Future typo",
            "En bloc bulk purchase",
            "Invalid zero price",
        ],
    }
)
raw_data.to_csv("raw_transactions_2.csv", index=False)

# 2. Jadual lookup daerah (ada perangkap duplicate key pada Klang)
district_lookup = pd.DataFrame(
    {
        "district": [
            "Petaling",
            "Hulu Langat",
            "Klang",
            "Klang",
            "Kuala Selangor",
            "Gombak",
            "Sepang",
        ],
        "zone": [
            "Central",
            "South-East",
            "West",
            "Port Zone",
            "North-West",
            "North",
            "South",
        ],
        "state": ["Selangor"] * 7,
    }
)
district_lookup.to_csv("district_lookup_2.csv", index=False)

print("Selesai! raw_transactions.csv dan district_lookup.csv berjaya dijana.")
