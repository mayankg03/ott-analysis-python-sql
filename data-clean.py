import pandas as pd
import re
from pathlib import Path

# -------------------------------
# FILE PATH SETUP
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent
PYTHON_DIR = BASE_DIR / "python"
SQL_DIR = BASE_DIR / "sql"
LOG_DIR = BASE_DIR / "logs"

PYTHON_DIR.mkdir(exist_ok=True)
SQL_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

RAW_FILE = BASE_DIR / "original_data.xlsx"

# -------------------------------
# LOAD DATA
# -------------------------------

df = pd.read_excel(RAW_FILE)

print("Initial Shape:", df.shape)

# Clean extra spaces from column names
df.columns = df.columns.str.strip()

print("Columns:\n", df.columns.tolist())

# Store original row/column count for final summary
raw_rows = len(df)
raw_columns = len(df.columns)

# -------------------------------
# COLUMN MAPPING
# -------------------------------

col_map = {
    "Timestamp": "Timestamp",
    "Q1. Write Name": "Name",
    "Q2. Your Age": "Age",
    "Q3. Gender": "Gender",
    "Q4. Occupation": "Occupation",
    "Q5. How many OTT platforms do you use?": "Subscriptions",
    "Q6. How much do you spend on OTT per month?": "Spending",
    "Q7. How much time do you spend daily on OTT?": "Watch_Time",
    "Q8. What do you watch most?": "Content_Type",
    "Q8. How many days per week do you watch OTT?": "Days_Per_Week",
    "Q9. How many shows/movies do you watch in a week?": "Shows_Per_Week",
    "Q10. How much content or Movies do you usually complete?": "Completion",
    "Q11. How likely are you to switch": "Switch",
    "Q12. How loyal are you": "Loyalty",
    "Q13. How likely are you to recommend": "NPS",
    "Q14. Name the Ott Platform you use?": "Platform",
    "Q15. Rate the platforms you use": "Rating"
}

# Dynamic rename
new_columns = {}

for col in df.columns:
    for key, value in col_map.items():
        if key.lower() in col.lower():
            new_columns[col] = value

df = df.rename(columns=new_columns)

print("Renamed Columns:\n", df.columns.tolist())

# -------------------------------
# REQUIRED COLUMN CHECK
# -------------------------------

required_cols = [
    "Timestamp", "Name", "Age", "Gender", "Occupation",
    "Subscriptions", "Spending", "Watch_Time", "Content_Type",
    "Days_Per_Week", "Shows_Per_Week", "Completion", "Switch",
    "Loyalty", "NPS", "Platform", "Rating"
]

missing_cols = [col for col in required_cols if col not in df.columns]

if missing_cols:
    raise ValueError(f"Missing required columns: {missing_cols}")

# Original Excel row number is useful for audit/logging.
# +2 because Excel row 1 is header and data starts from row 2.
df["Original_Row_Number"] = range(2, len(df) + 2)

# -------------------------------
# BASIC TEXT CLEANING
# -------------------------------

def clean_text(x):
    if pd.isna(x):
        return None

    x = str(x).strip()

    if x.lower() in ["", "nan", "none", "null"]:
        return None

    return x


for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].apply(clean_text)

# -------------------------------
# HELPER FUNCTIONS
# -------------------------------

def get_numbers(x):
    """
    Extracts numbers including decimal numbers.
    Example:
    0.75 -> ['0.75']
    200-300 -> ['200', '300']
    1K -> ['1']
    """
    if pd.isna(x):
        return []

    return re.findall(r"\d+(?:\.\d+)?", str(x))


def first_number(x):
    nums = get_numbers(x)

    if nums:
        return float(nums[0])

    return None


# -------------------------------
# AGE CLEANING
# -------------------------------

def parse_age(x):
    nums = get_numbers(x)

    if not nums:
        return None

    # Handles ranges such as 20-25
    if len(nums) >= 2 and ("-" in str(x) or "to" in str(x).lower()):
        value = (float(nums[0]) + float(nums[1])) / 2
    else:
        value = float(nums[0])

    # Basic realistic validation
    if value < 10 or value > 80:
        return None

    return value


# -------------------------------
# SUBSCRIPTIONS CLEANING
# -------------------------------

def parse_subscriptions(x):
    value = first_number(x)

    if value is None:
        return None

    # A normal OTT subscription count should not be extremely high
    if value < 0 or value > 15:
        return None

    return value


# -------------------------------
# SPENDING CLEANING
# -------------------------------

def parse_spending(x):
    if pd.isna(x):
        return None

    s = str(x).lower().strip()

    # Treat these as zero spending
    if s in ["0", "o"] or any(word in s for word in ["nothing", "zero", "₹0", "rs 0", "piracy"]):
        return 0

    # These are time-related answers, not spending answers
    # "month" is not included here because spending is normally monthly.
    if any(word in s for word in ["hour", "hr", "hrs", "hoyrs", "day", "week"]):
        return None

    # Unclear answers are treated as missing
    if any(word in s for word in ["don't know", "don’t know", "prefer not", "not sure", "less hours", "her month"]):
        return None

    s = (
        s.replace("rs", "")
         .replace("₹", "")
         .replace("+", "")
         .replace(",", "")
         .replace("per month", "")
         .replace("/month", "")
         .replace("monthly", "")
         .strip()
    )

    # Handles 1k, 1K, 1k approx
    if "k" in s:
        nums = get_numbers(s)
        return float(nums[0]) * 1000 if nums else None

    nums = get_numbers(s)

    # Handles ranges such as 200-300
    if len(nums) >= 2 and ("-" in s or "to" in s):
        return (float(nums[0]) + float(nums[1])) / 2

    if nums:
        value = float(nums[0])

        # Avoid unrealistic monthly spending outliers
        if value < 0 or value > 10000:
            return None

        return value

    return None


# -------------------------------
# WATCH TIME CLEANING
# -------------------------------

def parse_watch_time(x):
    if pd.isna(x):
        return None

    s = str(x).lower().strip()

    # Less than 30 minutes is treated as 0.5 hour
    if "less than 30" in s:
        return 0.5

    # Handles "one hour in a week"
    if "one hour in a week" in s:
        return 1 / 7

    # Handles minute-based answers
    if "min" in s or "minute" in s:
        nums = get_numbers(s)

        if nums:
            minutes = float(nums[0])
            return minutes / 60

        return None

    # Converts weekly watch time to daily average
    if "in a week" in s:
        nums = get_numbers(s)
        return float(nums[0]) / 7 if nums else None

    # Handles Sunday-only watch time as weekly average converted to daily average
    if "sunday" in s:
        nums = get_numbers(s)

        if len(nums) >= 2:
            weekly_hours = (float(nums[0]) + float(nums[1])) / 2
            return weekly_hours / 7

        if len(nums) == 1:
            return float(nums[0]) / 7

        return None

    # Non-specific answers are treated as missing
    if any(word in s for word in ["sometimes", "rarely", "not daily", "only weekend"]):
        return None

    nums = get_numbers(s)

    if not nums:
        return None

    # Handles ranges such as 2-4 hours
    if len(nums) >= 2 and ("-" in s or "to" in s):
        value = (float(nums[0]) + float(nums[1])) / 2
    else:
        value = float(nums[0])

    # Daily OTT watch time above 8 hours is treated as unrealistic for this analysis
    if value < 0 or value > 8:
        return None

    return value


# -------------------------------
# DAYS PER WEEK CLEANING
# -------------------------------

def parse_days_per_week(x):
    value = first_number(x)

    if value is None:
        return None

    if value < 0 or value > 7:
        return None

    return value


# -------------------------------
# SHOWS PER WEEK CLEANING
# -------------------------------

def parse_shows_per_week(x):
    value = first_number(x)

    if value is None:
        return None

    # Avoid unrealistic weekly show/movie count
    if value < 0 or value > 50:
        return None

    return value


# -------------------------------
# COMPLETION CLEANING
# -------------------------------

def parse_completion(x):
    value = first_number(x)

    if value is None:
        return None

    # If someone enters 75 instead of 0.75, treat it as 75%
    if value > 1:
        value = value / 100

    if value < 0 or value > 1:
        return None

    return value


# -------------------------------
# SWITCH / NPS / RATING CLEANING
# -------------------------------

def parse_scale(x, minimum, maximum):
    value = first_number(x)

    if value is None:
        return None

    if value < minimum or value > maximum:
        return None

    return value


# -------------------------------
# LOYALTY CLEANING
# -------------------------------

def clean_loyalty(x):
    if pd.isna(x):
        return None

    x = str(x).lower().strip()

    if "not" in x:
        return 1
    elif "neutral" in x:
        return 2
    elif "slightly" in x:
        return 3
    elif "very" in x:
        return 5
    elif "loyal" in x:
        return 4

    return None


# -------------------------------
# PLATFORM CLEANING
# -------------------------------

def clean_single_platform(platform):
    if pd.isna(platform):
        return None

    platform = str(platform).strip().strip(".")

    if platform == "" or platform.lower() in ["nan", "none", "null"]:
        return None

    replacements = {
        "netflix": "Netflix",
        "jio hotstar": "Jio Hotstar",
        "jiohotstar": "Jio Hotstar",
        "hotstar": "Jio Hotstar",
        "amazon prime": "Amazon Prime Video",
        "prime video": "Amazon Prime Video",
        "amazon prime video": "Amazon Prime Video",
        "zee5": "Zee5",
        "zee 5": "Zee5",
        "crunchyroll": "Crunchyroll",
        "fancode": "FanCode",
        "fan code": "FanCode",
        "castle": "Castle",
        "mostly pirated content": "Pirated Content",
        "pirated content": "Pirated Content"
    }

    key = platform.lower().strip()

    return replacements.get(key, platform.strip())


def split_platforms(x):
    if pd.isna(x):
        return []

    # Split platforms written with comma, semicolon, &, or "and"
    platforms = re.split(r",|;|&|\band\b", str(x), flags=re.IGNORECASE)

    cleaned_platforms = []

    for platform in platforms:
        cleaned = clean_single_platform(platform)

        if cleaned is not None and cleaned not in cleaned_platforms:
            cleaned_platforms.append(cleaned)

    return cleaned_platforms


# -------------------------------
# CREATE CLEANING WORKING COPY
# -------------------------------

clean_df = df.copy()

# -------------------------------
# PARSE RAW VALUES INTO CLEAN VALUES
# -------------------------------

clean_df["Age"] = clean_df["Age"].apply(parse_age)
clean_df["Subscriptions"] = clean_df["Subscriptions"].apply(parse_subscriptions)
clean_df["Spending"] = clean_df["Spending"].apply(parse_spending)
clean_df["Watch_Time"] = clean_df["Watch_Time"].apply(parse_watch_time)
clean_df["Days_Per_Week"] = clean_df["Days_Per_Week"].apply(parse_days_per_week)
clean_df["Shows_Per_Week"] = clean_df["Shows_Per_Week"].apply(parse_shows_per_week)
clean_df["Completion"] = clean_df["Completion"].apply(parse_completion)
clean_df["Switch"] = clean_df["Switch"].apply(lambda x: parse_scale(x, 1, 10))
clean_df["Loyalty"] = clean_df["Loyalty"].apply(clean_loyalty)
clean_df["NPS"] = clean_df["NPS"].apply(lambda x: parse_scale(x, 0, 10))
clean_df["Rating"] = clean_df["Rating"].apply(lambda x: parse_scale(x, 1, 5))

# Store platform list temporarily for validation and platform-level table creation
clean_df["Platform_List"] = clean_df["Platform"].apply(split_platforms)

# Standardized platform text for clean_data.xlsx
clean_df["Platform"] = clean_df["Platform_List"].apply(lambda x: ", ".join(x) if len(x) > 0 else None)

# -------------------------------
# INVALID ROW DETECTION
# -------------------------------

# Rows are not removed based on row number, name, or a specific platform.
# Rows are removed only when critical fields are missing/invalid
# or when too many important analytical fields are unusable.

clean_df["Invalid_NPS"] = clean_df["NPS"].isna()
clean_df["Invalid_Rating"] = clean_df["Rating"].isna()
clean_df["Invalid_Platform"] = clean_df["Platform_List"].apply(lambda x: len(x) == 0)
clean_df["Invalid_Subscriptions"] = clean_df["Subscriptions"].isna()
clean_df["Invalid_Watch_Time"] = clean_df["Watch_Time"].isna()
clean_df["Invalid_Days_Per_Week"] = clean_df["Days_Per_Week"].isna()
clean_df["Invalid_Shows_Per_Week"] = clean_df["Shows_Per_Week"].isna()
clean_df["Invalid_Completion"] = clean_df["Completion"].isna()
clean_df["Invalid_Loyalty"] = clean_df["Loyalty"].isna()

invalid_check_cols = [
    "Invalid_Subscriptions",
    "Invalid_Watch_Time",
    "Invalid_Days_Per_Week",
    "Invalid_Shows_Per_Week",
    "Invalid_Completion",
    "Invalid_Loyalty"
]

clean_df["Invalid_Field_Count"] = clean_df[invalid_check_cols].sum(axis=1)

# Removal rules:
# 1. NPS missing/invalid
# 2. Rating missing/invalid
# 3. Platform missing/invalid
# 4. Too many important fields invalid
# 5. Both subscription count and shows-per-week invalid, indicating poor response quality
remove_condition = (
    clean_df["Invalid_NPS"]
    | clean_df["Invalid_Rating"]
    | clean_df["Invalid_Platform"]
    | (clean_df["Invalid_Field_Count"] >= 4)
    | (clean_df["Invalid_Subscriptions"] & clean_df["Invalid_Shows_Per_Week"])
)

removed_rows = clean_df[remove_condition].copy()
clean_df = clean_df[~remove_condition].copy()

# -------------------------------
# REMOVED ROWS LOG
# -------------------------------

reason_cols = [
    "Invalid_NPS",
    "Invalid_Rating",
    "Invalid_Platform",
    "Invalid_Subscriptions",
    "Invalid_Watch_Time",
    "Invalid_Days_Per_Week",
    "Invalid_Shows_Per_Week",
    "Invalid_Completion",
    "Invalid_Loyalty",
    "Invalid_Field_Count"
]

def create_removal_reason(row):
    reasons = []

    if row.get("Invalid_NPS", False):
        reasons.append("Invalid or missing NPS")
    if row.get("Invalid_Rating", False):
        reasons.append("Invalid or missing Rating")
    if row.get("Invalid_Platform", False):
        reasons.append("Invalid or missing Platform")
    if row.get("Invalid_Subscriptions", False) and row.get("Invalid_Shows_Per_Week", False):
        reasons.append("Both Subscriptions and Shows_Per_Week invalid")
    if row.get("Invalid_Field_Count", 0) >= 4:
        reasons.append("Too many important analytical fields invalid")

    return "; ".join(reasons)


if not removed_rows.empty:
    removed_log_cols = [
        "Original_Row_Number", "Timestamp", "Name", "Age", "Gender", "Occupation",
        "Subscriptions", "Spending", "Watch_Time", "Content_Type",
        "Days_Per_Week", "Shows_Per_Week", "Completion", "Switch",
        "Loyalty", "NPS", "Platform", "Rating"
    ]

    removed_log_cols = [col for col in removed_log_cols if col in removed_rows.columns]

    removed_log = removed_rows[removed_log_cols + reason_cols].copy()
    removed_log["Removal_Reason"] = removed_log.apply(create_removal_reason, axis=1)

    removed_log.to_csv(LOG_DIR / "removed_rows.csv", index=False)
else:
    pd.DataFrame({
        "Message": ["No rows were removed."]
    }).to_csv(LOG_DIR / "removed_rows.csv", index=False)

# -------------------------------
# NULL HANDLING
# -------------------------------

# Numeric missing values are filled with median after removing poor-quality rows.
numeric_cols = [
    "Age", "Subscriptions", "Spending", "Watch_Time", "Days_Per_Week",
    "Shows_Per_Week", "Completion", "Switch", "Loyalty", "NPS", "Rating"
]

for col in numeric_cols:
    median_value = clean_df[col].median()

    if pd.isna(median_value):
        median_value = 0

    clean_df[col] = clean_df[col].fillna(median_value)

# Categorical missing values are filled with clear labels.
clean_df["Name"] = clean_df["Name"].fillna("Anonymous")
clean_df["Gender"] = clean_df["Gender"].fillna("Unknown")
clean_df["Occupation"] = clean_df["Occupation"].fillna("Other")
clean_df["Content_Type"] = clean_df["Content_Type"].fillna("Other")
clean_df["Platform"] = clean_df["Platform"].fillna("Unknown")

# -------------------------------
# DATA TYPE CLEANING
# -------------------------------

int_cols = [
    "Age", "Subscriptions", "Days_Per_Week", "Shows_Per_Week",
    "Switch", "Loyalty", "NPS", "Rating"
]

for col in int_cols:
    clean_df[col] = clean_df[col].round().astype(int)

clean_df["Spending"] = clean_df["Spending"].round(2)
clean_df["Watch_Time"] = clean_df["Watch_Time"].round(2)
clean_df["Completion"] = clean_df["Completion"].round(2)

# Timestamp formatting
clean_df["Timestamp"] = pd.to_datetime(clean_df["Timestamp"], errors="coerce")
clean_df["Timestamp"] = clean_df["Timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")
clean_df["Timestamp"] = clean_df["Timestamp"].fillna("Unknown")

# -------------------------------
# FEATURE ENGINEERING
# -------------------------------

clean_df["Engagement"] = (
    clean_df["Watch_Time"]
    * clean_df["Days_Per_Week"]
    * clean_df["Shows_Per_Week"]
)

clean_df["Engagement"] = clean_df["Engagement"].round(2)

# Convert completion from 0-1 scale to 1-5 scale before calculating satisfaction
clean_df["Completion_Score"] = clean_df["Completion"] * 5

clean_df["Satisfaction"] = clean_df[[
    "Completion_Score",
    "Loyalty",
    "Rating"
]].mean(axis=1)

clean_df["Satisfaction"] = clean_df["Satisfaction"].round(2)


def nps_category(x):
    if x >= 9:
        return "Promoter"
    elif x >= 7:
        return "Passive"
    else:
        return "Detractor"


clean_df["NPS_Type"] = clean_df["NPS"].apply(nps_category)

# -------------------------------
# CREATE User_ID
# -------------------------------

clean_df = clean_df.reset_index(drop=True)
clean_df["User_ID"] = range(1, len(clean_df) + 1)

# -------------------------------
# FINAL COLUMN ORDER
# -------------------------------

clean_data_cols = [
    "User_ID", "Timestamp", "Name", "Age", "Gender", "Occupation",
    "Subscriptions", "Spending", "Watch_Time", "Content_Type",
    "Days_Per_Week", "Shows_Per_Week", "Completion", "Completion_Score",
    "Switch", "Loyalty", "NPS", "Platform", "Rating",
    "Engagement", "Satisfaction", "NPS_Type"
]

clean_df = clean_df[clean_data_cols + ["Platform_List"]]

# -------------------------------
# CREATE USER TABLE
# -------------------------------

# This keeps all original user_data columns:
# User_ID, Timestamp, Name, Age, Gender, Occupation,
# Subscriptions, Spending, Engagement, Satisfaction, NPS, NPS_Type
# and adds extra useful columns for stronger SQL analysis.

user_data = clean_df[[
    "User_ID", "Timestamp", "Name", "Age", "Gender", "Occupation",
    "Subscriptions", "Spending",

    "Watch_Time", "Days_Per_Week", "Shows_Per_Week",
    "Completion", "Completion_Score", "Switch", "Loyalty",

    "Engagement", "Satisfaction", "NPS", "NPS_Type"
]]

# -------------------------------
# CREATE PLATFORM TABLE
# -------------------------------

# This keeps all original platform_data columns:
# User_ID, Timestamp, Platform, Rating
# and adds extra useful columns for platform-level analysis.

platform_rows = []

for _, row in clean_df.iterrows():
    for platform in row["Platform_List"]:
        platform_rows.append({
            "User_ID": row["User_ID"],
            "Timestamp": row["Timestamp"],
            "Platform": platform,
            "Rating": row["Rating"],
            "Satisfaction": row["Satisfaction"],
            "NPS": row["NPS"],
            "NPS_Type": row["NPS_Type"]
        })

platform_data = pd.DataFrame(platform_rows)

# -------------------------------
# EXPORT FILES
# -------------------------------

# Remove helper column before exporting clean_data.xlsx
clean_export = clean_df.drop(columns=["Platform_List"])

clean_export.to_excel(PYTHON_DIR / "clean_data.xlsx", index=False)
user_data.to_csv(SQL_DIR / "user_data.csv", index=False)
platform_data.to_csv(SQL_DIR / "platform_data.csv", index=False)

# -------------------------------
# CLEANING SUMMARY
# -------------------------------

summary = {
    "Raw rows": raw_rows,
    "Removed rows": len(removed_rows),
    "Final cleaned rows": len(clean_export),
    "User table rows": len(user_data),
    "Platform table rows": len(platform_data),
    "Raw columns": raw_columns,
    "Cleaned columns": clean_export.shape[1],
    "User table columns": user_data.shape[1],
    "Platform table columns": platform_data.shape[1]
}

summary_df = pd.DataFrame(list(summary.items()), columns=["Metric", "Value"])
summary_df.to_csv(LOG_DIR / "cleaning_summary.csv", index=False)

print("After Cleaning Shape:", clean_export.shape)
print("Removed Rows:", len(removed_rows))
print("Remaining Nulls:\n", clean_export.isnull().sum())
print("User Data Shape:", user_data.shape)
print("Platform Data Shape:", platform_data.shape)
print("✅ Files created successfully")
print(f"Cleaned Excel saved to: {PYTHON_DIR / 'clean_data.xlsx'}")
print(f"User CSV saved to: {SQL_DIR / 'user_data.csv'}")
print(f"Platform CSV saved to: {SQL_DIR / 'platform_data.csv'}")
print(f"Cleaning logs saved to: {LOG_DIR}")