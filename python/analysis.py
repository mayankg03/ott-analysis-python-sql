import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# -------------------------------
# FILE PATH SETUP
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
SQL_DIR = PROJECT_DIR / "sql"
VISUALS_DIR = BASE_DIR / "visuals"
OUTPUTS_DIR = BASE_DIR / "outputs"

VISUALS_DIR.mkdir(exist_ok=True)
OUTPUTS_DIR.mkdir(exist_ok=True)

CLEAN_DATA_FILE = BASE_DIR / "clean_data.xlsx"
PLATFORM_DATA_FILE = SQL_DIR / "platform_data.csv"

# Set True if you want charts to open while running the script.
# Charts are saved to the visuals folder in both cases.
SHOW_CHARTS = False

# -------------------------------
# LOAD DATA
# -------------------------------

df = pd.read_excel(CLEAN_DATA_FILE)
platform_df = pd.read_csv(PLATFORM_DATA_FILE)

print("Clean Data Shape:", df.shape)
print("Platform Data Shape:", platform_df.shape)

# -------------------------------
# REQUIRED COLUMN CHECK
# -------------------------------

required_clean_cols = [
    "User_ID", "Timestamp", "Name", "Age", "Gender", "Occupation",
    "Subscriptions", "Spending", "Watch_Time", "Content_Type",
    "Days_Per_Week", "Shows_Per_Week", "Completion", "Completion_Score",
    "Switch", "Loyalty", "NPS", "Platform", "Rating",
    "Engagement", "Satisfaction", "NPS_Type"
]

required_platform_cols = [
    "User_ID", "Timestamp", "Platform", "Rating",
    "Satisfaction", "NPS", "NPS_Type"
]

missing_clean_cols = [col for col in required_clean_cols if col not in df.columns]
missing_platform_cols = [col for col in required_platform_cols if col not in platform_df.columns]

if missing_clean_cols:
    raise ValueError(f"Missing columns in clean_data.xlsx: {missing_clean_cols}")

if missing_platform_cols:
    raise ValueError(f"Missing columns in platform_data.csv: {missing_platform_cols}")

# -------------------------------
# BASIC DATA CHECKS
# -------------------------------

print("\nMissing Values in Clean Data:")
print(df.isnull().sum())

print("\nDuplicate User_ID Count:")
print(df["User_ID"].duplicated().sum())

print("\nUnique Users:", df["User_ID"].nunique())
print("Unique Platforms:", platform_df["Platform"].nunique())

# -------------------------------
# HELPER FUNCTIONS
# -------------------------------

def save_chart(filename):
    """
    Saves each chart in the visuals folder.
    """
    plt.tight_layout()
    plt.savefig(VISUALS_DIR / filename, dpi=300, bbox_inches="tight")

    if SHOW_CHARTS:
        plt.show()

    plt.close()


def calculate_nps(data):
    """
    NPS = % Promoters - % Detractors
    Promoters: NPS >= 9
    Passives: NPS 7-8
    Detractors: NPS <= 6
    """
    total = len(data)

    if total == 0:
        return 0

    promoters = len(data[data["NPS"] >= 9])
    detractors = len(data[data["NPS"] <= 6])

    return ((promoters - detractors) / total) * 100


# -------------------------------
# SUMMARY METRICS
# -------------------------------

total_users = len(df)
avg_satisfaction = df["Satisfaction"].mean()
avg_engagement = df["Engagement"].mean()
avg_nps = df["NPS"].mean()
overall_nps_score = calculate_nps(df)

promoters = len(df[df["NPS_Type"] == "Promoter"])
passives = len(df[df["NPS_Type"] == "Passive"])
detractors = len(df[df["NPS_Type"] == "Detractor"])

promoter_pct = (promoters / total_users) * 100
passive_pct = (passives / total_users) * 100
detractor_pct = (detractors / total_users) * 100

print("\n-------------------------------")
print("SUMMARY METRICS")
print("-------------------------------")
print("Total Users:", total_users)
print("Average Satisfaction:", round(avg_satisfaction, 2))
print("Average Engagement:", round(avg_engagement, 2))
print("Average NPS:", round(avg_nps, 2))
print("Overall NPS Score:", round(overall_nps_score, 2))
print("Promoters:", promoters, f"({promoter_pct:.1f}%)")
print("Passives:", passives, f"({passive_pct:.1f}%)")
print("Detractors:", detractors, f"({detractor_pct:.1f}%)")

summary_metrics = pd.DataFrame({
    "Metric": [
        "Total Users",
        "Average Satisfaction",
        "Average Engagement",
        "Average NPS",
        "Overall NPS Score",
        "Promoters",
        "Passives",
        "Detractors",
        "Promoter %",
        "Passive %",
        "Detractor %"
    ],
    "Value": [
        total_users,
        round(avg_satisfaction, 2),
        round(avg_engagement, 2),
        round(avg_nps, 2),
        round(overall_nps_score, 2),
        promoters,
        passives,
        detractors,
        round(promoter_pct, 2),
        round(passive_pct, 2),
        round(detractor_pct, 2)
    ]
})

summary_metrics.to_csv(OUTPUTS_DIR / "summary_metrics.csv", index=False)

# -------------------------------
# ENGAGEMENT GROUP ANALYSIS
# -------------------------------

df["Engagement_Group"] = df["Engagement"].apply(
    lambda x: "High Engagement" if x > 50 else "Low/Moderate Engagement"
)

high_group = df[df["Engagement"] > 50]
low_group = df[df["Engagement"] <= 50]

high_satisfaction = high_group["Satisfaction"].mean()
low_satisfaction = low_group["Satisfaction"].mean()

if low_satisfaction != 0:
    satisfaction_increase = ((high_satisfaction - low_satisfaction) / low_satisfaction) * 100
else:
    satisfaction_increase = 0

high_nps = calculate_nps(high_group)
low_nps = calculate_nps(low_group)

engagement_summary = df.groupby("Engagement_Group").agg(
    Users=("User_ID", "count"),
    Avg_Engagement=("Engagement", "mean"),
    Avg_Satisfaction=("Satisfaction", "mean"),
    Avg_NPS=("NPS", "mean")
).reset_index()

engagement_summary[["Avg_Engagement", "Avg_Satisfaction", "Avg_NPS"]] = engagement_summary[
    ["Avg_Engagement", "Avg_Satisfaction", "Avg_NPS"]
].round(2)

engagement_summary.to_csv(OUTPUTS_DIR / "engagement_summary.csv", index=False)

print("\n-------------------------------")
print("ENGAGEMENT ANALYSIS")
print("-------------------------------")
print("High Engagement Users:", len(high_group))
print("Low/Moderate Engagement Users:", len(low_group))
print("High Engagement Avg Satisfaction:", round(high_satisfaction, 2))
print("Low/Moderate Engagement Avg Satisfaction:", round(low_satisfaction, 2))
print("Increase in Satisfaction:", round(satisfaction_increase, 2), "%")
print("High Engagement NPS:", round(high_nps, 2))
print("Low/Moderate Engagement NPS:", round(low_nps, 2))

# -------------------------------
# PLATFORM ANALYSIS
# -------------------------------

platform_summary = platform_df.groupby("Platform").agg(
    Users=("User_ID", "nunique"),
    Avg_Rating=("Rating", "mean"),
    Avg_Satisfaction=("Satisfaction", "mean"),
    Avg_NPS=("NPS", "mean")
).reset_index()

platform_summary[["Avg_Rating", "Avg_Satisfaction", "Avg_NPS"]] = platform_summary[
    ["Avg_Rating", "Avg_Satisfaction", "Avg_NPS"]
].round(2)

platform_summary = platform_summary.sort_values(
    by=["Users", "Avg_Rating"],
    ascending=[False, False]
)

platform_summary.to_csv(OUTPUTS_DIR / "platform_summary.csv", index=False)

print("\n-------------------------------")
print("PLATFORM SUMMARY")
print("-------------------------------")
print(platform_summary)

# -------------------------------
# DEMOGRAPHIC ANALYSIS
# -------------------------------

gender_summary = df.groupby("Gender").agg(
    Users=("User_ID", "count"),
    Avg_Engagement=("Engagement", "mean"),
    Avg_Satisfaction=("Satisfaction", "mean"),
    Avg_NPS=("NPS", "mean")
).reset_index()

gender_summary[["Avg_Engagement", "Avg_Satisfaction", "Avg_NPS"]] = gender_summary[
    ["Avg_Engagement", "Avg_Satisfaction", "Avg_NPS"]
].round(2)

occupation_summary = df.groupby("Occupation").agg(
    Users=("User_ID", "count"),
    Avg_Engagement=("Engagement", "mean"),
    Avg_Satisfaction=("Satisfaction", "mean"),
    Avg_NPS=("NPS", "mean")
).reset_index()

occupation_summary[["Avg_Engagement", "Avg_Satisfaction", "Avg_NPS"]] = occupation_summary[
    ["Avg_Engagement", "Avg_Satisfaction", "Avg_NPS"]
].round(2)

gender_summary.to_csv(OUTPUTS_DIR / "gender_summary.csv", index=False)
occupation_summary.to_csv(OUTPUTS_DIR / "occupation_summary.csv", index=False)

# -------------------------------
# SPENDING AND SUBSCRIPTION ANALYSIS
# -------------------------------

df["Spending_Group"] = df["Spending"].apply(
    lambda x: "High Spending" if x >= 300 else "Low/Moderate Spending"
)

df["Subscription_Group"] = df["Subscriptions"].apply(
    lambda x: "Multi-Platform User" if x >= 3 else "Low-Platform User"
)

spending_summary = df.groupby("Spending_Group").agg(
    Users=("User_ID", "count"),
    Avg_Spending=("Spending", "mean"),
    Avg_Satisfaction=("Satisfaction", "mean"),
    Avg_NPS=("NPS", "mean")
).reset_index()

subscription_summary = df.groupby("Subscription_Group").agg(
    Users=("User_ID", "count"),
    Avg_Subscriptions=("Subscriptions", "mean"),
    Avg_Satisfaction=("Satisfaction", "mean"),
    Avg_NPS=("NPS", "mean")
).reset_index()

spending_summary[["Avg_Spending", "Avg_Satisfaction", "Avg_NPS"]] = spending_summary[
    ["Avg_Spending", "Avg_Satisfaction", "Avg_NPS"]
].round(2)

subscription_summary[["Avg_Subscriptions", "Avg_Satisfaction", "Avg_NPS"]] = subscription_summary[
    ["Avg_Subscriptions", "Avg_Satisfaction", "Avg_NPS"]
].round(2)

spending_summary.to_csv(OUTPUTS_DIR / "spending_summary.csv", index=False)
subscription_summary.to_csv(OUTPUTS_DIR / "subscription_summary.csv", index=False)

# -------------------------------
# CORRELATION HEATMAP
# -------------------------------

numeric_cols = [
    "Age", "Subscriptions", "Spending", "Watch_Time",
    "Days_Per_Week", "Shows_Per_Week", "Completion",
    "Completion_Score", "Switch", "Loyalty", "NPS",
    "Rating", "Engagement", "Satisfaction"
]

corr = df[numeric_cols].corr()

print("\n-------------------------------")
print("CORRELATION MATRIX")
print("-------------------------------")
print(corr.round(2))

corr.round(2).to_csv(OUTPUTS_DIR / "correlation_matrix.csv")

plt.figure(figsize=(13, 8))
sns.heatmap(corr, annot=True, fmt=".2f", linewidths=0.5)
plt.title("Correlation Matrix of OTT User Metrics")
save_chart("correlation_heatmap.png")

# -------------------------------
# ENGAGEMENT VS SATISFACTION
# -------------------------------

plt.figure(figsize=(8, 5))
plt.scatter(df["Engagement"], df["Satisfaction"], alpha=0.75)
plt.xlabel("Engagement")
plt.ylabel("Satisfaction")
plt.title("Engagement vs Satisfaction")
save_chart("engagement_vs_satisfaction.png")

# -------------------------------
# NPS DISTRIBUTION
# -------------------------------

nps_order = ["Detractor", "Passive", "Promoter"]
nps_counts = df["NPS_Type"].value_counts().reindex(nps_order, fill_value=0)

plt.figure(figsize=(7, 5))
nps_counts.plot(kind="bar")
plt.title("NPS Distribution")
plt.xlabel("NPS Type")
plt.ylabel("Number of Users")
plt.xticks(rotation=0)
save_chart("nps_distribution.png")

# -------------------------------
# PLATFORM RATING COMPARISON
# -------------------------------

platform_rating = platform_summary.sort_values("Avg_Rating", ascending=True)

plt.figure(figsize=(9, 5))
plt.barh(platform_rating["Platform"], platform_rating["Avg_Rating"])
plt.title("Average Rating by Platform")
plt.xlabel("Average Rating")
plt.ylabel("Platform")
save_chart("platform_rating_comparison.png")

# -------------------------------
# AGE VS ENGAGEMENT
# -------------------------------

age_engagement = df.groupby("Age")["Engagement"].mean().reset_index()
age_engagement = age_engagement.sort_values("Age")

plt.figure(figsize=(9, 5))
plt.plot(age_engagement["Age"], age_engagement["Engagement"], marker="o")
plt.title("Average Engagement by Age")
plt.xlabel("Age")
plt.ylabel("Average Engagement")
save_chart("age_vs_engagement.png")

# -------------------------------
# ENGAGEMENT VS LOYALTY
# -------------------------------

plt.figure(figsize=(8, 5))
plt.scatter(df["Engagement"], df["Loyalty"], alpha=0.75)
plt.xlabel("Engagement")
plt.ylabel("Loyalty")
plt.title("Engagement vs Loyalty")
save_chart("engagement_vs_loyalty.png")

# -------------------------------
# PLATFORM USAGE SHARE
# -------------------------------

platform_counts = platform_df["Platform"].value_counts()

plt.figure(figsize=(9, 7))
plt.pie(
    platform_counts,
    labels=platform_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Platform Usage Share")
save_chart("platform_usage_share.png")

# -------------------------------
# SATISFACTION BY NPS TYPE
# -------------------------------

plt.figure(figsize=(8, 5))
sns.boxplot(
    data=df,
    x="NPS_Type",
    y="Satisfaction",
    order=nps_order
)
plt.title("Satisfaction by NPS Type")
plt.xlabel("NPS Type")
plt.ylabel("Satisfaction")
save_chart("satisfaction_by_nps_type.png")

# -------------------------------
# ENGAGEMENT GROUP SATISFACTION
# -------------------------------

engagement_plot = engagement_summary.sort_values("Avg_Satisfaction")

plt.figure(figsize=(7, 5))
plt.bar(
    engagement_plot["Engagement_Group"],
    engagement_plot["Avg_Satisfaction"]
)
plt.title("Average Satisfaction by Engagement Group")
plt.xlabel("Engagement Group")
plt.ylabel("Average Satisfaction")
save_chart("satisfaction_by_engagement_group.png")

# -------------------------------
# FINAL MESSAGE
# -------------------------------

print("\n✅ Analysis completed successfully")
print(f"Charts saved to: {VISUALS_DIR}")
print(f"Summary outputs saved to: {OUTPUTS_DIR}")