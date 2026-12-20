import glob
import os
import pandas as pd

# 1. आउटपुट फ़ोल्डर बनाना (Power BI के लिए)
out_dir = r"C:\cyclistic_capstone\powerbi_data"
os.makedirs(out_dir, exist_ok=True)

# 2. सारी 12 CSV फ़ाइलें लोड और मर्ज करना
files = sorted(glob.glob(r"C:\cyclistic_capstone\row_csv\*.csv"))
df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)

print(f"Original Rows: {len(df):,}")

# 3. Duplicates हटाना
df = df.drop_duplicates()
print(f"After dropping duplicates: {len(df):,}")

# 4. Datetime कन्वर्ट करना
df['started_at'] = pd.to_datetime(df['started_at'])
df['ended_at'] = pd.to_datetime(df['ended_at'])

# 5. नए कॉलम बनाना (Feature Engineering)
df['ride_length_mins'] = (df['ended_at'] - df['started_at']).dt.total_seconds() / 60
df['day_of_week'] = df['started_at'].dt.day_name()
df['month'] = df['started_at'].dt.strftime('%Y-%m')
df['hour'] = df['started_at'].dt.hour

# 6. गलत/अजीब राइड्स हटाना (<= 1 मिनट से कम या > 24 घंटे / 1440 मिनट)
df_clean = df[(df['ride_length_mins'] >= 1) & (df['ride_length_mins'] <= 1440)].copy()
print(f"Clean Rows (1 min to 24 hrs): {len(df_clean):,}")
print(f"Removed Invalid Rides: {len(df) - len(df_clean):,}")

# 7. मुख्य एनालिसिस (Terminal में देखने के लिए)
print("\n--- 1. MEMBER VS CASUAL SUMMARY ---")
summary_rider = df_clean.groupby('member_casual')['ride_length_mins'].agg(['count', 'mean', 'median', 'max'])
print(summary_rider)

print("\n--- 2. BIKE TYPE BY RIDER TYPE ---")
print(pd.crosstab(df_clean['member_casual'], df_clean['rideable_type']))

# 8. Power BI के लिए Summary CSVs एक्सपोर्ट करना
# A. दिन के हिसाब से राइड्स और औसत समय
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
by_day = df_clean.groupby(['day_of_week', 'member_casual']).agg(
    total_rides=('ride_id', 'count'),
    avg_ride_mins=('ride_length_mins', 'mean')
).reset_index()
by_day.to_csv(os.path.join(out_dir, 'summary_by_day.csv'), index=False)

# B. महीने के हिसाब से ट्रेंड (Seasonal)
by_month = df_clean.groupby(['month', 'member_casual']).agg(
    total_rides=('ride_id', 'count'),
    avg_ride_mins=('ride_length_mins', 'mean')
).reset_index()
by_month.to_csv(os.path.join(out_dir, 'summary_by_month.csv'), index=False)

# C. घंटे के हिसाब से (Peak Hours)
by_hour = df_clean.groupby(['hour', 'member_casual']).agg(
    total_rides=('ride_id', 'count'),
    avg_ride_mins=('ride_length_mins', 'mean')
).reset_index()
by_hour.to_csv(os.path.join(out_dir, 'summary_by_hour.csv'), index=False)

# D. बाइक टाइप के हिसाब से
by_bike = df_clean.groupby(['rideable_type', 'member_casual']).agg(
    total_rides=('ride_id', 'count'),
    avg_ride_mins=('ride_length_mins', 'mean')
).reset_index()
by_bike.to_csv(os.path.join(out_dir, 'summary_by_bike.csv'), index=False)

print(f"\nDONE! सारी Power BI फ़ाइलें यहाँ सेव हो गई हैं: {out_dir}")