# OTT Platform Consumer Analytics Project

## Project Overview

This project analyzes OTT platform user behavior using survey data collected as part of an MBA Business Analytics academic live project.

The project focuses on understanding user engagement, satisfaction, loyalty, NPS, spending behavior, platform usage, and switching intention. The analysis was performed using Python for data cleaning and visualization, SQL for structured querying and segmentation, and Excel/CSV files for dataset storage.

The project demonstrates an end-to-end analytics workflow:

```text
Survey Data Collection
        ↓
Raw Data Storage
        ↓
Data Cleaning and Validation
        ↓
Feature Engineering
        ↓
Python Analysis and Visualizations
        ↓
SQL Analysis and Segmentation
        ↓
Business Insights and Reporting
```

---

## Visual Insights Preview

The project includes Python-generated visuals for exploratory analysis and business storytelling.

### NPS Distribution and Platform Usage

| NPS Distribution                                       | Platform Usage Share                                           |
| ------------------------------------------------------ | -------------------------------------------------------------- |
| ![NPS Distribution](python/visuals/nps_distribution.png) | ![Platform Usage Share](python/visuals/platform_usage_share.png) |

**Insight:** The NPS distribution shows the balance of promoters, passives, and detractors, while the platform usage chart highlights which OTT platforms are most commonly used by respondents.

### Platform Rating and Engagement Analysis

| Platform Rating Comparison                                                 | Engagement vs Satisfaction                                                 |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| ![Platform Rating Comparison](python/visuals/platform_rating_comparison.png) | ![Engagement vs Satisfaction](python/visuals/engagement_vs_satisfaction.png) |

**Insight:** The platform rating chart compares average user ratings across OTT platforms, while the engagement vs satisfaction chart helps examine whether more active users also report higher satisfaction.

### Satisfaction and Correlation Analysis

| Satisfaction by NPS Type                                               | Correlation Heatmap                                          |
| ---------------------------------------------------------------------- | ------------------------------------------------------------ |
| ![Satisfaction by NPS Type](python/visuals/satisfaction_by_nps_type.png) | ![Correlation Heatmap](python/visuals/correlation_heatmap.png) |

**Insight:** The satisfaction by NPS type chart shows how satisfaction differs across promoters, passives, and detractors, while the correlation heatmap summarizes relationships between key numerical variables.

---

## Project Type

This was a **6-member group academic live project** completed as part of MBA Business Analytics coursework.

## My Contribution

Data collection was handled by four group members. The technical analytics work was assigned to me and one other member.

My contribution included:

- Preparing the raw survey dataset for analysis
- Renaming long Google Form question headers into analytical column names
- Cleaning and standardizing messy survey responses
- Handling missing values and invalid responses
- Removing poor-quality responses using validation rules
- Creating calculated fields such as `Engagement`, `Completion_Score`, `Satisfaction`, and `NPS_Type`
- Creating SQL-ready datasets
- Performing Python-based exploratory analysis
- Creating visualizations using Python
- Writing SQL queries for segmentation, ranking, NPS, platform, engagement, spending, and loyalty analysis
- Documenting the project workflow and outputs

---

## Business Objective

The objective of this project is to analyze OTT user behavior and answer business questions such as:

- Which OTT platforms are used most frequently?
- Which platforms have better average ratings and satisfaction levels?
- How does engagement affect user satisfaction?
- What is the overall NPS score and NPS distribution?
- How do spending and subscriptions relate to satisfaction and NPS?
- Which user groups show higher switching risk?
- Which users can be classified as promoters, detractors, high-risk users, or strong advocates?

---

## Tools and Technologies Used

| Tool / Technology | Purpose                                                                  |
| ----------------- | ------------------------------------------------------------------------ |
| Python            | Data cleaning, feature engineering, exploratory analysis, visualizations |
| Pandas            | Reading, cleaning, transforming, and exporting datasets                  |
| Matplotlib        | Creating charts and graphs                                               |
| Seaborn           | Correlation heatmap and statistical visualizations                       |
| Excel             | Raw and cleaned dataset storage                                          |
| CSV               | SQL-ready dataset storage                                                |
| MySQL             | SQL database creation and structured analysis                            |
| MySQL Workbench   | Importing CSV files and running SQL queries                              |

---

## Project Folder Structure

```text
project/
│
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── original_data.xlsx
├── data-clean.py
│
├── python/
│   ├── clean_data.xlsx
│   ├── analysis.py
│   ├── visuals/
│   │   ├── correlation_heatmap.png
│   │   ├── engagement_vs_satisfaction.png
│   │   ├── nps_distribution.png
│   │   ├── platform_rating_comparison.png
│   │   ├── age_vs_engagement.png
│   │   ├── engagement_vs_loyalty.png
│   │   ├── platform_usage_share.png
│   │   ├── satisfaction_by_nps_type.png
│   │   └── satisfaction_by_engagement_group.png
│   │
│   └── outputs/
│       ├── summary_metrics.csv
│       ├── engagement_summary.csv
│       ├── platform_summary.csv
│       ├── gender_summary.csv
│       ├── occupation_summary.csv
│       ├── spending_summary.csv
│       ├── subscription_summary.csv
│       └── correlation_matrix.csv
│
├── sql/
│   ├── user_data.csv
│   ├── platform_data.csv
│   └── analysis.sql
│
└── logs/
    ├── removed_rows.csv
    └── cleaning_summary.csv
```

---

## Dataset Files

| File                          | Description                                                                            |
| ----------------------------- | -------------------------------------------------------------------------------------- |
| `original_data.xlsx`        | Raw Google Form survey data with original long question headers and original responses |
| `python/clean_data.xlsx`    | Final cleaned dataset used for Python analysis                                         |
| `sql/user_data.csv`         | User-level SQL dataset generated from the cleaned data                                 |
| `sql/platform_data.csv`     | Platform-level SQL dataset where each user-platform combination is stored separately   |
| `logs/removed_rows.csv`     | Log of removed invalid/poor-quality responses and removal reasons                      |
| `logs/cleaning_summary.csv` | Summary of raw rows, removed rows, final rows, and output table sizes                  |

---

## Dataset Summary

| Dataset                    | Rows | Columns | Purpose                               |
| -------------------------- | ---: | ------: | ------------------------------------- |
| `original_data.xlsx`     |   76 |      17 | Raw survey data                       |
| `python/clean_data.xlsx` |   75 |      22 | Final cleaned Python analysis dataset |
| `sql/user_data.csv`      |   75 |      19 | SQL user-level dataset                |
| `sql/platform_data.csv`  |  160 |       7 | SQL platform-level dataset            |

The raw dataset originally contained **76 responses**. During cleaning, **one poor-quality/invalid response was removed** based on general validation rules. The final cleaned dataset contains **75 valid users**.

`platform_data.csv` contains more rows than `user_data.csv` because one user may use multiple OTT platforms. Therefore, platform responses were split into one row per user-platform combination.

Example:

```text
User_ID 1 → Netflix
User_ID 1 → Amazon Prime Video
User_ID 1 → Jio Hotstar
```

This structure makes platform-wise SQL analysis more accurate.

---

## Main Columns in Cleaned Dataset

| Column               | Description                              |
| -------------------- | ---------------------------------------- |
| `User_ID`          | New sequential user ID after cleaning    |
| `Timestamp`        | Survey response timestamp                |
| `Name`             | Anonymized respondent name/label         |
| `Age`              | Respondent age                           |
| `Gender`           | Respondent gender                        |
| `Occupation`       | Respondent occupation                    |
| `Subscriptions`    | Number of OTT platforms used             |
| `Spending`         | Monthly OTT spending                     |
| `Watch_Time`       | Daily average watch time                 |
| `Days_Per_Week`    | Number of days per week user watches OTT |
| `Shows_Per_Week`   | Number of shows/movies watched per week  |
| `Completion`       | Content completion rate on 0–1 scale    |
| `Completion_Score` | Completion converted to 1–5 scale       |
| `Switch`           | Likelihood of switching platform         |
| `Loyalty`          | User loyalty score                       |
| `NPS`              | Net Promoter Score response              |
| `Platform`         | OTT platforms used                       |
| `Rating`           | Platform rating                          |
| `Engagement`       | Calculated engagement metric             |
| `Satisfaction`     | Calculated satisfaction score            |
| `NPS_Type`         | Detractor, Passive, or Promoter          |

---

## Data Cleaning Process

The data cleaning was performed using `data-clean.py`.

The cleaning process includes:

### 1. Header Renaming

Long Google Form question headers were renamed into shorter analytical names such as:

```text
Q2. Your Age → Age
Q6. How much do you spend on OTT per month? → Spending
Q13. How likely are you to recommend → NPS
```

### 2. Text Cleaning

Blank values, extra spaces, and null-like text values were standardized.

Examples of null-like values handled:

```text
blank
nan
none
null
```

### 3. Numeric Standardization

Messy survey responses were converted into usable numeric values.

| Raw Input            | Cleaned Meaning |
| -------------------- | --------------- |
| `1K`               | `1000`        |
| `200-300`          | `250`         |
| `Less than 30 min` | `0.5` hours   |
| `75%`              | `0.75`        |
| `Very loyal`       | `5`           |

### 4. Validation Rules

Rows were not removed manually by row number or name.

Invalid rows were removed only when they failed general validation rules such as:

- NPS missing or invalid
- Rating missing or invalid
- Platform missing or invalid
- Too many important analytical fields invalid
- Both subscription count and shows per week invalid

This makes the cleaning process transparent and defensible.

### 5. Missing Value Handling

After removing poor-quality responses:

- Numeric missing values were filled using median values
- Categorical missing values were filled using clear labels such as `Unknown`, `Other`, or `Anonymous`

### 6. Feature Engineering

| Feature              | Purpose                                                                     |
| -------------------- | --------------------------------------------------------------------------- |
| `Engagement`       | Measures user activity based on watch time, days watched, and shows watched |
| `Completion_Score` | Converts completion from 0–1 scale to 1–5 scale                           |
| `Satisfaction`     | Combines completion score, loyalty, and rating                              |
| `NPS_Type`         | Categorizes users into Promoter, Passive, or Detractor                      |

---

## Key Calculated Metrics

### Engagement

```text
Engagement = Watch_Time × Days_Per_Week × Shows_Per_Week
```

### Completion Score

```text
Completion_Score = Completion × 5
```

### Satisfaction

```text
Satisfaction = Average of Completion_Score, Loyalty, and Rating
```

### NPS Type

| NPS Score | Category  |
| --------: | --------- |
|     9–10 | Promoter  |
|      7–8 | Passive   |
|      0–6 | Detractor |

### NPS Score

```text
NPS Score = % Promoters - % Detractors
```

---

## Python Analysis

Python analysis is performed using:

```text
python/analysis.py
```

The Python script uses:

```text
python/clean_data.xlsx
sql/platform_data.csv
```

`python/clean_data.xlsx` is used for user-level Python analysis, while `sql/platform_data.csv` is used for accurate platform-level analysis because platforms are split properly.

### Python Analysis Includes

- Summary metrics
- Engagement group analysis
- NPS calculation
- NPS distribution
- Platform summary
- Demographic analysis
- Spending and subscription analysis
- Correlation matrix
- Engagement vs satisfaction analysis
- Engagement vs loyalty analysis
- Satisfaction by NPS type
- Platform usage share
- Platform rating comparison

### Python Visuals Created

| Chart                                    | Purpose                                                |
| ---------------------------------------- | ------------------------------------------------------ |
| `correlation_heatmap.png`              | Shows relationships between numeric variables          |
| `engagement_vs_satisfaction.png`       | Shows relationship between engagement and satisfaction |
| `nps_distribution.png`                 | Shows user distribution by NPS type                    |
| `platform_rating_comparison.png`       | Compares average rating by platform                    |
| `age_vs_engagement.png`                | Shows engagement pattern by age                        |
| `engagement_vs_loyalty.png`            | Shows relationship between engagement and loyalty      |
| `platform_usage_share.png`             | Shows platform usage share                             |
| `satisfaction_by_nps_type.png`         | Compares satisfaction across NPS groups                |
| `satisfaction_by_engagement_group.png` | Compares satisfaction by engagement group              |

### Python Output Tables

| Output File                  | Purpose                                               |
| ---------------------------- | ----------------------------------------------------- |
| `summary_metrics.csv`      | Overall KPI summary                                   |
| `engagement_summary.csv`   | Engagement group summary                              |
| `platform_summary.csv`     | Platform usage, rating, satisfaction, and NPS summary |
| `gender_summary.csv`       | Gender-wise analysis                                  |
| `occupation_summary.csv`   | Occupation-wise analysis                              |
| `spending_summary.csv`     | Spending group analysis                               |
| `subscription_summary.csv` | Subscription group analysis                           |
| `correlation_matrix.csv`   | Numeric correlation matrix                            |

---

## Key Insights / Analysis Summary

Based on the cleaned dataset and generated analysis outputs:

- The final cleaned dataset contains **75 valid users** after removing one poor-quality response.
- The platform-level dataset contains **160 user-platform records**, because users may use more than one OTT platform.
- The overall average satisfaction score is **3.31**.
- The overall NPS score is **-34.67**, indicating a higher share of detractors than promoters in the sample.
- **Detractors form 53.33%** of users, while **promoters form 18.67%**.
- Netflix has the highest usage count among the analyzed platforms, followed by Jio Hotstar and Amazon Prime Video.
- Multi-platform users show higher average satisfaction than low-platform users.
- High-spending users show better average NPS than low/moderate-spending users.
- Engagement, loyalty, satisfaction, and completion behavior are useful indicators for understanding OTT user experience.

These findings are exploratory because the dataset is based on a small academic survey sample.

---

## SQL Analysis

SQL analysis is performed using:

```text
sql/analysis.sql
```

The SQL file is written for **MySQL 8+ / MySQL Workbench**.

SQL outputs are viewed as query results inside MySQL Workbench. This project does not store separate SQL screenshots because Python-generated charts are used for visual reporting, while SQL is used for validation, segmentation, ranking, and structured business analysis.

The SQL workflow includes:

```text
Database creation
        ↓
Table creation
        ↓
CSV import into SQL tables
        ↓
Data validation checks
        ↓
View creation
        ↓
SQL analysis queries
```

### SQL Tables

| Table             | Source File               | Purpose                 |
| ----------------- | ------------------------- | ----------------------- |
| `user_data`     | `sql/user_data.csv`     | User-level analysis     |
| `platform_data` | `sql/platform_data.csv` | Platform-level analysis |

### SQL Views

| View                   | Purpose                                                                                                                       |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `v_user_segments`    | Creates reusable user segments such as engagement group, spending group, age group, subscription group, and switch risk group |
| `v_platform_summary` | Creates platform-level summary including users, ratings, satisfaction, NPS, and platform NPS score                            |

Views do not create extra CSV files. They are reusable SQL queries stored inside MySQL.

### SQL Analysis Includes

- Basic data checks
- Null value checks
- Range validation checks
- Overall KPI summary
- NPS score calculation
- NPS distribution
- Engagement impact analysis
- Satisfaction lift from engagement
- Platform usage analysis
- Platform rating and satisfaction ranking
- Platform vs user behavior analysis
- Spending group analysis
- Subscription group analysis
- Age group analysis
- Occupation-wise analysis
- Gender-wise analysis
- Loyalty analysis
- Switching intention analysis
- Correlation-style relationship analysis
- Actionable user segmentation
- Top users by engagement

### SQL Results Summary

SQL was used to generate query-based outputs for validation, segmentation, ranking, and business analysis after importing `user_data.csv` and `platform_data.csv` into MySQL Workbench.

| SQL Result Area         | Example Output / Insight                                                             |
| ----------------------- | ------------------------------------------------------------------------------------ |
| Data validation         | Verified user-level and platform-level table structure after CSV import              |
| Row count checks        | Confirmed 75 user-level records and 160 platform-level records                       |
| NPS analysis            | Classified users into promoters, passives, and detractors and calculated overall NPS |
| Platform ranking        | Ranked OTT platforms by user count, average rating, satisfaction, and NPS            |
| Engagement segmentation | Compared high-engagement users with low/moderate-engagement users                    |
| Spending analysis       | Compared satisfaction and NPS across spending groups                                 |
| Subscription analysis   | Compared low-platform users with multi-platform users                                |
| Switching risk analysis | Segmented users based on likelihood of switching OTT platforms                       |
| User segmentation       | Created reusable user groups using SQL views for easier analysis                     |

### Example SQL Business Questions Answered

| Business Question                                          | SQL Output Type                 |
| ---------------------------------------------------------- | ------------------------------- |
| Which OTT platform has the highest number of users?        | Platform usage ranking          |
| Which platform has the highest average rating?             | Platform rating summary         |
| What is the overall NPS score?                             | NPS calculation                 |
| How many users are promoters, passives, and detractors?    | NPS distribution                |
| Which users have high engagement?                          | Engagement segmentation         |
| Which users show higher switching risk?                    | Switch-risk segmentation        |
| How does spending group relate to satisfaction and NPS?    | Spending group summary          |
| How does subscription count relate to satisfaction?        | Subscription group summary      |
| Which platforms have stronger satisfaction and NPS scores? | Platform performance comparison |

---

## Important SQL Import Note

Use:

```text
MySQL Workbench → Table Data Import Wizard
```

Import order:

1. `user_data.csv`
2. `platform_data.csv`

`user_data.csv` must be imported first because `platform_data` references `User_ID` from `user_data`.

While importing `platform_data.csv`, do not map any CSV column to `Platform_Row_ID`. It should be auto-generated by MySQL.

---

## Data Validation and Logs

The project includes a `logs/` folder to make the cleaning process transparent.

| Log File                 | Purpose                                                                  |
| ------------------------ | ------------------------------------------------------------------------ |
| `removed_rows.csv`     | Shows removed responses and the reason for removal                       |
| `cleaning_summary.csv` | Shows raw rows, removed rows, final cleaned rows, and output table sizes |

This makes the project more reproducible and easier to explain.

---

## How to Run the Project

### Prerequisites

- Python 3.x
- MySQL 8+ / MySQL Workbench
- Required Python libraries listed in `requirements.txt`

### 1. Install Python Libraries

```bash
pip install -r requirements.txt
```

### 2. Run Data Cleaning

From the main project folder:

```bash
python data-clean.py
```

This creates/updates:

```text
python/clean_data.xlsx
sql/user_data.csv
sql/platform_data.csv
logs/removed_rows.csv
logs/cleaning_summary.csv
```

### 3. Run Python Analysis

From the main project folder:

```bash
python python/analysis.py
```

This creates/updates:

```text
python/visuals/
python/outputs/
```

### 4. Run SQL Analysis

Open `sql/analysis.sql` in MySQL Workbench.

Step 1: Run the database and table creation section.

Step 2: Import the CSV files using Table Data Import Wizard:

1. `sql/user_data.csv`
2. `sql/platform_data.csv`

Step 3: Run the remaining SQL validation, views, and analysis queries.

---

## Key Project Strengths

- Complete end-to-end analytics workflow
- Clean folder structure
- Raw data retained separately
- Cleaned data generated using a reproducible Python script
- Invalid rows removed through validation rules, not manual deletion
- Missing values handled properly
- SQL-ready user-level and platform-level datasets created
- Platform data split correctly for accurate platform-wise analysis
- Python visuals created for storytelling
- SQL queries used for structured business analysis
- Logs maintained for cleaning transparency
- Suitable for beginner-to-intermediate data/business analytics portfolio

---

## Limitations

This project is based on a small academic survey sample. Therefore, the findings should be interpreted as exploratory insights rather than final market-level conclusions.

The dataset is survey-based, so results may be affected by:

- Small sample size
- Self-reported responses
- Respondent bias
- Limited demographic diversity
- Academic project context

---

## Suitable For

This project can be used as a portfolio sample for roles such as:

- Data Analyst Intern
- Business Analyst Intern
- Marketing Analyst Intern
- SQL Analyst Intern
- Business Analytics Intern
- Junior Data Analyst
- Junior Business Analyst

---

## Project Status

The project currently includes:

- Raw data
- Data-cleaning script
- Cleaned Python dataset
- SQL-ready datasets
- Python analysis script
- Python visuals
- Python output summaries
- SQL database and analysis script
- Cleaning logs
- README documentation

The project is complete and ready for portfolio, internship, or entry-level analytics job applications.

---

## Author / Maintainer

**Mayank Garg**
MBA Business Analytics Student

Responsible for major technical analytics work including data cleaning, Python analysis, SQL analysis, visualization, and project documentation.

This project was completed as part of a 6-member academic group live project.
