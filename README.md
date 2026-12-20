# cyclistic-bike-share-analysis
End-to-end analysis of ~6.4M Cyclistic bike-share trips (Nov 2025 – Nov 2026) using Python (pandas) and Power BI to uncover casual vs. member riding trends and drive annual membership growth.
# Cyclistic Bike-Share Analysis (Case Study)

**Google Data Analytics Professional Certificate — Capstone Project (Track A)**

## Project Overview
This project analyzes 12 months of historical bike-share trip data (**November 2025 – November 2026**, ~6.4M raw records) for **Cyclistic**, a fictional bike-share company in Chicago. The goal is to understand how **casual riders** and **annual members** use Cyclistic bikes differently and provide data-backed recommendations to convert casual riders into annual members.

## Tech Stack
- **Python (VS Code):** `pandas`, `glob`, `os` — Data merging, cleaning, validation, and feature engineering (~6.4M rows exceeded standard Excel limits).
- **Power BI Desktop:** Interactive dashboard design, DAX calculated columns (`Day_Num` sorting logic), KPI cards, and trend visualizations.

## Data Processing & Cleaning
- **Source:** Publicly available Divvy trip data provided by Motivate International Inc. (12 monthly CSV files: `202511` to `202611`).
- **Original Rows:** `6,386,337`
- **Cleaning Steps:**
  - Removed `35` duplicate rows.
  - Converted `started_at` and `ended_at` to datetime format.
  - Engineered new features: `ride_length_mins`, `day_of_week`, `month`, and `hour`.
  - Filtered out invalid rides (`< 1 minute` or `> 24 hours`), removing `164,337` outlier records.
- **Final Clean Rows:** `6,221,998`
- **Aggregated Exports for Power BI:** `summary_by_day.csv`, `summary_by_month.csv`, `summary_by_hour.csv`, `summary_by_bike.csv`.

## Key Findings
1. **Ride Duration:** Casual riders average **17.88 minutes/ride** (median ~11.01 min), compared to **11.81 minutes/ride** (median ~8.45 min) for annual members — indicating leisure vs. commute behavior.
2. **Weekly & Hourly Trends:** Annual members show peak activity aligned with weekday commuting hours, whereas casual riders show stronger weekend and leisure-oriented riding patterns.
3. **Seasonality:** Ride volume climbs sharply during warmer months and drops during winter.
4. **Bike Preference:** Both groups strongly prefer **electric bikes** over classic bikes.

## Dashboard Preview
![Cyclistic Power BI Dashboard](Screenshot%202026-12-18%20173912.png)


## Top 3 Business Recommendations
1. **Launch Weekend/Leisure Membership Tiers:** Target casual riders taking longer weekend trips with flexible annual passes.
2. **Run Seasonal Pre-Summer Campaigns:** Roll out early-bird annual membership discounts between March and May before peak summer demand.
3. **Bundle Electric Bike Perks:** Offer discounted or free electric bike unlock fees exclusively for annual members.
