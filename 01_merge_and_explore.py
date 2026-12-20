import glob
import pandas as pd

# 1. row_csv फ़ोल्डर से सारी 12 CSV फ़ाइलें उठाना
files = sorted(glob.glob(r"C:\cyclistic_capstone\row_csv\*.csv"))
print(f"Total files found: {len(files)}")

# 2. हर फ़ाइल को पढ़कर एक साथ जोड़ना (merge)
df_list = []
for f in files:
    temp = pd.read_csv(f)
    print(f"Loaded: {f.split('\\')[-1]} -> {len(temp):,} rows")
    df_list.append(temp)

df = pd.concat(df_list, ignore_index=True)

# 3. डेटा का पहला चेक (Data Health Check)
print("\n--- MERGED DATA SUMMARY ---")
print(f"Total Rows: {len(df):,}")
print(f"Total Columns: {len(df.columns)}")
print("Columns:", list(df.columns))

print("\nMissing Values (हर कॉलम में कितने खाली सेल हैं):")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nRider Types (member_casual):")
print(df['member_casual'].value_counts(dropna=False))

print("\nBike Types (rideable_type):")
print(df['rideable_type'].value_counts(dropna=False))