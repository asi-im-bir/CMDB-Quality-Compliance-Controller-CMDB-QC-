import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# --- CONFIGURATION ---
INPUT_FILE = 'CMDB_Input.xlsx'
OUTPUT_DIR = 'Compliance_Reports'
REVIEW_THRESHOLD_DAYS = 90
TODAY = datetime.now()

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- 1. FUNCTION TO CREATE FAKE CMDB DATA ---
def generate_fake_data(filename):
    """Generates synthetic CMDB data with intentional compliance gaps."""
    print("Generating synthetic corporate data...")
    
    ASSET_COUNT = 45 
    
    # --- Data Pools ---
    asset_names_pool = [f"Server {i}" for i in range(15)] + [f"DB {i}" for i in range(15)] + [f"Network Device {i}" for i in range(15)]
    owners_pool = ['MISSING'] * 5 + ['Ayse Yilmaz'] * 15 + ['Mehmet Can'] * 15 + ['DevOps Team'] * 10 
    criticality_pool = ['High'] * 15 + ['Medium'] * 20 + ['Low'] * 10
    
    # --- Create Lists of the exact length ASSET_COUNT ---
    asset_ids = [f"ASSET-{i:03d}" for i in range(1, ASSET_COUNT + 1)]
    asset_names = np.random.choice(asset_names_pool, size=ASSET_COUNT, replace=False)
    criticality = np.random.choice(criticality_pool, size=ASSET_COUNT)
    owners = np.random.choice(owners_pool, size=ASSET_COUNT)
    status = np.random.choice(['Active', 'Active', 'Decommissioned'], size=ASSET_COUNT)

    # Generate review dates
    review_dates = [
        (TODAY - timedelta(days=np.random.randint(15, 150))).strftime('%Y-%m-%d')
        for _ in range(ASSET_COUNT)
    ]
    
    # Create the initial DataFrame
    data = {
        'Asset ID': asset_ids,
        'Asset Name': asset_names,
        'Criticality Level': criticality,
        'Asset Owner': owners,
        'Last Review Date': review_dates,
        'Status': status
    }
    
    fake_df = pd.DataFrame(data)
    
    # Intentionally introduce compliance gaps (High Criticality Assets with NO Owner)
    np.random.seed(42) 
    high_crit_indices = fake_df[fake_df['Criticality Level'] == 'High'].sample(n=3, replace=False, random_state=42).index
    fake_df.loc[high_crit_indices, 'Asset Owner'] = np.nan 

    fake_df.to_excel(filename, index=False)
    print(f"✅ Input file '{filename}' generated successfully with intentional gaps.")
    return fake_df

# --- EXECUTE DATA GENERATION ---
df = generate_fake_data(INPUT_FILE)


# --- 2. DATA LOADING AND PREPROCESSING ---
print("\n--- Starting compliance analysis ---")

# Replace NaN (empty cells) with 'MISSING' for filtering
df['Asset Owner'] = df['Asset Owner'].fillna('MISSING')
df['Criticality Level'] = df['Criticality Level'].fillna('UNKNOWN') 

# --- 3. COMPLIANCE CHECK 1 - MISSING OWNER (NIS 2 ACCOUNTABILITY) ---
print("Check 1: Identifying High Criticality assets with missing ownership...")

# Filter: Asset is 'High' Criticality AND Owner is 'MISSING'
missing_owner_high_risk = df[
    (df['Criticality Level'] == 'High') & 
    (df['Asset Owner'] == 'MISSING')
]

# Select columns for the report
report_owner_gap = missing_owner_high_risk[['Asset ID', 'Asset Name', 'Criticality Level']]

print(f"Check 1 Complete: Found {len(report_owner_gap)} high-risk assets with missing ownership.")


# --- 4. COMPLIANCE CHECK 2 - REVIEW OVERDUE (ISO 27001 CONTROL GAP) ---
print("Check 2: Identifying critical/medium assets with overdue reviews...")

# Convert the date column to datetime objects. 
# 'errors='coerce'' turns unparseable dates into NaT (Not a Time).
df['Last Review Date'] = pd.to_datetime(df['Last Review Date'], errors='coerce')

# --- FIX: Drop rows where the date conversion failed (NaT) ---
# This prevents errors during the date subtraction calculation.
df_clean = df.dropna(subset=['Last Review Date'])

# Calculate the age of the review in days
df_clean['Days Overdue'] = (TODAY - df_clean['Last Review Date']).dt.days

# Filter: Review is older than threshold (90 days) AND Criticality is High OR Medium
overdue_reviews = df_clean[
    (df_clean['Days Overdue'] > REVIEW_THRESHOLD_DAYS) & 
    (df_clean['Criticality Level'].isin(['High', 'Medium']))
]

# Select columns for the report
report_overdue = overdue_reviews[
    ['Asset ID', 'Asset Name', 'Asset Owner', 'Days Overdue']
]

print(f"Check 2 Complete: Found {len(report_overdue)} critical/medium assets with overdue reviews.")
# --- 5. REPORT GENERATION (OUTPUT) ---
print("\n--- Generating final compliance reports (using CSV format) ---")
timestamp = TODAY.strftime("%Y%m%d_%H%M")

# Report 1: Missing Ownership (Highest risk)
# Changed to .to_csv for better compatibility
report_owner_gap.to_csv(
    os.path.join(OUTPUT_DIR, f'REPORT_1_Missing_Owner_CRITICAL_{timestamp}.csv'),
    index=False
)

# Report 2: Review Overdue (Control Plan Action)
# Changed to .to_csv for better compatibility
report_overdue.to_csv(
    os.path.join(OUTPUT_DIR, f'REPORT_2_Review_Overdue_{timestamp}.csv'),
    index=False
)

print("\n------------------------------------------------")
print("✅ Project Execution Successful! (CMDB-QC)")
print(f"Reports saved as CSV files in the '{OUTPUT_DIR}' folder.")
print("------------------------------------------------")