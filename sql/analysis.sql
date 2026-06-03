-- -------------------------------
-- DATABASE SETUP
-- -------------------------------

CREATE DATABASE ott_platform_analysis
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE ott_platform_analysis;

-- -------------------------------
-- TABLE SETUP
-- -------------------------------

CREATE TABLE user_data (
    User_ID INT PRIMARY KEY,
    `Timestamp` DATETIME,
    `Name` VARCHAR(100),
    Age INT,
    Gender VARCHAR(50),
    Occupation VARCHAR(100),
    Subscriptions INT,
    Spending DECIMAL(10,2),
    Watch_Time DECIMAL(10,2),
    Days_Per_Week INT,
    Shows_Per_Week INT,
    Completion DECIMAL(5,2),
    Completion_Score DECIMAL(5,2),
    `Switch` INT,
    Loyalty INT,
    Engagement DECIMAL(10,2),
    Satisfaction DECIMAL(5,2),
    NPS INT,
    NPS_Type VARCHAR(30)
);

CREATE TABLE platform_data (
    Platform_Row_ID INT AUTO_INCREMENT PRIMARY KEY,
    User_ID INT,
    `Timestamp` DATETIME,
    Platform VARCHAR(100),
    Rating INT,
    Satisfaction DECIMAL(5,2),
    NPS INT,
    NPS_Type VARCHAR(30),

    CONSTRAINT fk_platform_user
        FOREIGN KEY (User_ID)
        REFERENCES user_data(User_ID)
);

-- -------------------------------
-- INDEX SETUP
-- -------------------------------

CREATE INDEX idx_user_gender ON user_data(Gender);
CREATE INDEX idx_user_occupation ON user_data(Occupation);
CREATE INDEX idx_user_nps_type ON user_data(NPS_Type);
CREATE INDEX idx_user_engagement ON user_data(Engagement);
CREATE INDEX idx_user_satisfaction ON user_data(Satisfaction);
CREATE INDEX idx_platform_user ON platform_data(User_ID);
CREATE INDEX idx_platform_name ON platform_data(Platform);

-- -------------------------------
-- BASIC DATA CHECKS
-- -------------------------------

SELECT 
    COUNT(*) AS Total_User_Rows,
    COUNT(DISTINCT User_ID) AS Unique_Users
FROM user_data;

SELECT 
    COUNT(*) AS Total_Platform_Rows,
    COUNT(DISTINCT User_ID) AS Users_In_Platform_Data,
    COUNT(DISTINCT Platform) AS Unique_Platforms
FROM platform_data;

SELECT 
    User_ID,
    COUNT(*) AS Platforms_Used
FROM platform_data
GROUP BY User_ID
ORDER BY Platforms_Used DESC, User_ID;

-- -------------------------------
-- NULL VALUE CHECKS
-- -------------------------------

SELECT 
    SUM(CASE WHEN User_ID IS NULL THEN 1 ELSE 0 END) AS Missing_User_ID,
    SUM(CASE WHEN Age IS NULL THEN 1 ELSE 0 END) AS Missing_Age,
    SUM(CASE WHEN Gender IS NULL THEN 1 ELSE 0 END) AS Missing_Gender,
    SUM(CASE WHEN Occupation IS NULL THEN 1 ELSE 0 END) AS Missing_Occupation,
    SUM(CASE WHEN Subscriptions IS NULL THEN 1 ELSE 0 END) AS Missing_Subscriptions,
    SUM(CASE WHEN Spending IS NULL THEN 1 ELSE 0 END) AS Missing_Spending,
    SUM(CASE WHEN Watch_Time IS NULL THEN 1 ELSE 0 END) AS Missing_Watch_Time,
    SUM(CASE WHEN Days_Per_Week IS NULL THEN 1 ELSE 0 END) AS Missing_Days_Per_Week,
    SUM(CASE WHEN Shows_Per_Week IS NULL THEN 1 ELSE 0 END) AS Missing_Shows_Per_Week,
    SUM(CASE WHEN Completion IS NULL THEN 1 ELSE 0 END) AS Missing_Completion,
    SUM(CASE WHEN Completion_Score IS NULL THEN 1 ELSE 0 END) AS Missing_Completion_Score,
    SUM(CASE WHEN `Switch` IS NULL THEN 1 ELSE 0 END) AS Missing_Switch,
    SUM(CASE WHEN Loyalty IS NULL THEN 1 ELSE 0 END) AS Missing_Loyalty,
    SUM(CASE WHEN Engagement IS NULL THEN 1 ELSE 0 END) AS Missing_Engagement,
    SUM(CASE WHEN Satisfaction IS NULL THEN 1 ELSE 0 END) AS Missing_Satisfaction,
    SUM(CASE WHEN NPS IS NULL THEN 1 ELSE 0 END) AS Missing_NPS,
    SUM(CASE WHEN NPS_Type IS NULL THEN 1 ELSE 0 END) AS Missing_NPS_Type
FROM user_data;

SELECT 
    SUM(CASE WHEN User_ID IS NULL THEN 1 ELSE 0 END) AS Missing_User_ID,
    SUM(CASE WHEN Platform IS NULL THEN 1 ELSE 0 END) AS Missing_Platform,
    SUM(CASE WHEN Rating IS NULL THEN 1 ELSE 0 END) AS Missing_Rating,
    SUM(CASE WHEN Satisfaction IS NULL THEN 1 ELSE 0 END) AS Missing_Satisfaction,
    SUM(CASE WHEN NPS IS NULL THEN 1 ELSE 0 END) AS Missing_NPS,
    SUM(CASE WHEN NPS_Type IS NULL THEN 1 ELSE 0 END) AS Missing_NPS_Type
FROM platform_data;

-- -------------------------------
-- RANGE VALIDATION CHECKS
-- -------------------------------

SELECT 
    SUM(CASE WHEN Age < 10 OR Age > 80 THEN 1 ELSE 0 END) AS Invalid_Age,
    SUM(CASE WHEN Subscriptions < 0 OR Subscriptions > 15 THEN 1 ELSE 0 END) AS Invalid_Subscriptions,
    SUM(CASE WHEN Spending < 0 OR Spending > 10000 THEN 1 ELSE 0 END) AS Invalid_Spending,
    SUM(CASE WHEN Watch_Time < 0 OR Watch_Time > 8 THEN 1 ELSE 0 END) AS Invalid_Watch_Time,
    SUM(CASE WHEN Days_Per_Week < 0 OR Days_Per_Week > 7 THEN 1 ELSE 0 END) AS Invalid_Days_Per_Week,
    SUM(CASE WHEN Shows_Per_Week < 0 OR Shows_Per_Week > 50 THEN 1 ELSE 0 END) AS Invalid_Shows_Per_Week,
    SUM(CASE WHEN Completion < 0 OR Completion > 1 THEN 1 ELSE 0 END) AS Invalid_Completion,
    SUM(CASE WHEN Completion_Score < 0 OR Completion_Score > 5 THEN 1 ELSE 0 END) AS Invalid_Completion_Score,
    SUM(CASE WHEN `Switch` < 1 OR `Switch` > 10 THEN 1 ELSE 0 END) AS Invalid_Switch,
    SUM(CASE WHEN Loyalty < 1 OR Loyalty > 5 THEN 1 ELSE 0 END) AS Invalid_Loyalty,
    SUM(CASE WHEN NPS < 0 OR NPS > 10 THEN 1 ELSE 0 END) AS Invalid_NPS,
    SUM(CASE WHEN Satisfaction < 0 OR Satisfaction > 5 THEN 1 ELSE 0 END) AS Invalid_Satisfaction
FROM user_data;

SELECT 
    SUM(CASE WHEN Rating < 1 OR Rating > 5 THEN 1 ELSE 0 END) AS Invalid_Rating,
    SUM(CASE WHEN NPS < 0 OR NPS > 10 THEN 1 ELSE 0 END) AS Invalid_NPS,
    SUM(CASE WHEN Satisfaction < 0 OR Satisfaction > 5 THEN 1 ELSE 0 END) AS Invalid_Satisfaction
FROM platform_data;

-- -------------------------------
-- VIEW CREATION
-- -------------------------------

DROP VIEW IF EXISTS v_user_segments;
DROP VIEW IF EXISTS v_platform_summary;

CREATE VIEW v_user_segments AS
SELECT
    User_ID,
    `Timestamp`,
    `Name`,
    Age,
    Gender,
    Occupation,
    Subscriptions,
    Spending,
    Watch_Time,
    Days_Per_Week,
    Shows_Per_Week,
    Completion,
    Completion_Score,
    `Switch`,
    Loyalty,
    Engagement,
    Satisfaction,
    NPS,
    NPS_Type,

    CASE 
        WHEN Age < 25 THEN 'Below 25'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        ELSE '45+'
    END AS Age_Group,

    CASE 
        WHEN Engagement > 50 THEN 'High Engagement'
        ELSE 'Low/Moderate Engagement'
    END AS Engagement_Group,

    CASE 
        WHEN Spending >= 300 THEN 'High Spending'
        ELSE 'Low/Moderate Spending'
    END AS Spending_Group,

    CASE 
        WHEN Subscriptions >= 3 THEN 'Multi-Platform User'
        ELSE 'Low-Platform User'
    END AS Subscription_Group,

    CASE 
        WHEN `Switch` >= 8 THEN 'High Switch Risk'
        WHEN `Switch` BETWEEN 4 AND 7 THEN 'Moderate Switch Risk'
        ELSE 'Low Switch Risk'
    END AS Switch_Risk_Group

FROM user_data;

CREATE VIEW v_platform_summary AS
SELECT 
    Platform,
    COUNT(*) AS Platform_Rows,
    COUNT(DISTINCT User_ID) AS Users,
    ROUND(AVG(Rating), 2) AS Avg_Rating,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(
        (
            (
                SUM(CASE WHEN NPS >= 9 THEN 1 ELSE 0 END)
                -
                SUM(CASE WHEN NPS <= 6 THEN 1 ELSE 0 END)
            ) * 100.0
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS Platform_NPS_Score
FROM platform_data
GROUP BY Platform;

-- -------------------------------
-- OVERALL KPI SUMMARY
-- -------------------------------

SELECT 
    COUNT(*) AS Total_Users,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Spending), 2) AS Avg_Spending,
    ROUND(AVG(Subscriptions), 2) AS Avg_Subscriptions,
    ROUND(AVG(Watch_Time), 2) AS Avg_Daily_Watch_Time,
    ROUND(AVG(Loyalty), 2) AS Avg_Loyalty,
    ROUND(AVG(`Switch`), 2) AS Avg_Switching_Intention
FROM user_data;

-- -------------------------------
-- NPS SCORE
-- -------------------------------

SELECT 
    COUNT(*) AS Total_Users,
    SUM(CASE WHEN NPS >= 9 THEN 1 ELSE 0 END) AS Promoters,
    SUM(CASE WHEN NPS BETWEEN 7 AND 8 THEN 1 ELSE 0 END) AS Passives,
    SUM(CASE WHEN NPS <= 6 THEN 1 ELSE 0 END) AS Detractors,

    ROUND(SUM(CASE WHEN NPS >= 9 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS Promoter_Percentage,
    ROUND(SUM(CASE WHEN NPS BETWEEN 7 AND 8 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS Passive_Percentage,
    ROUND(SUM(CASE WHEN NPS <= 6 THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS Detractor_Percentage,

    ROUND(
        (
            (
                SUM(CASE WHEN NPS >= 9 THEN 1 ELSE 0 END)
                -
                SUM(CASE WHEN NPS <= 6 THEN 1 ELSE 0 END)
            ) * 100.0
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS NPS_Score
FROM user_data;

-- -------------------------------
-- NPS DISTRIBUTION
-- -------------------------------

SELECT 
    NPS_Type,
    COUNT(*) AS Users,
    ROUND(COUNT(*) * 100.0 / NULLIF((SELECT COUNT(*) FROM user_data), 0), 2) AS Percentage
FROM user_data
GROUP BY NPS_Type
ORDER BY FIELD(NPS_Type, 'Detractor', 'Passive', 'Promoter');

-- -------------------------------
-- ENGAGEMENT IMPACT ANALYSIS
-- -------------------------------

SELECT 
    Engagement_Group,
    COUNT(*) AS Users,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Loyalty), 2) AS Avg_Loyalty,
    ROUND(AVG(`Switch`), 2) AS Avg_Switching_Intention
FROM v_user_segments
GROUP BY Engagement_Group
ORDER BY Avg_Satisfaction DESC;

-- -------------------------------
-- SATISFACTION LIFT FROM ENGAGEMENT
-- -------------------------------

WITH engagement_stats AS (
    SELECT 
        Engagement_Group,
        COUNT(*) AS Users,
        ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction
    FROM v_user_segments
    GROUP BY Engagement_Group
)

SELECT 
    high_group.Users AS High_Engagement_Users,
    low_group.Users AS Low_Moderate_Engagement_Users,
    high_group.Avg_Satisfaction AS High_Engagement_Satisfaction,
    low_group.Avg_Satisfaction AS Low_Moderate_Engagement_Satisfaction,
    ROUND(
        (
            (high_group.Avg_Satisfaction - low_group.Avg_Satisfaction)
            / NULLIF(low_group.Avg_Satisfaction, 0)
        ) * 100,
        2
    ) AS Satisfaction_Lift_Percentage
FROM engagement_stats high_group
JOIN engagement_stats low_group
WHERE high_group.Engagement_Group = 'High Engagement'
  AND low_group.Engagement_Group = 'Low/Moderate Engagement';

-- -------------------------------
-- PLATFORM USAGE ANALYSIS
-- -------------------------------

SELECT 
    Platform,
    Users,
    Platform_Rows,
    ROUND(Users * 100.0 / NULLIF((SELECT COUNT(DISTINCT User_ID) FROM user_data), 0), 2) AS User_Reach_Percentage
FROM v_platform_summary
ORDER BY Users DESC, Platform;

-- -------------------------------
-- PLATFORM RATING AND SATISFACTION RANKING
-- -------------------------------

SELECT 
    RANK() OVER (ORDER BY Avg_Rating DESC, Users DESC) AS Rating_Rank,
    RANK() OVER (ORDER BY Avg_Satisfaction DESC, Users DESC) AS Satisfaction_Rank,
    Platform,
    Users,
    Avg_Rating,
    Avg_Satisfaction,
    Avg_NPS,
    Platform_NPS_Score
FROM v_platform_summary
ORDER BY Rating_Rank, Satisfaction_Rank;

-- -------------------------------
-- PLATFORM VS USER BEHAVIOUR
-- -------------------------------

SELECT 
    p.Platform,
    COUNT(DISTINCT u.User_ID) AS Users,
    ROUND(AVG(u.Engagement), 2) AS Avg_User_Engagement,
    ROUND(AVG(u.Satisfaction), 2) AS Avg_User_Satisfaction,
    ROUND(AVG(u.Spending), 2) AS Avg_User_Spending,
    ROUND(AVG(u.Subscriptions), 2) AS Avg_Subscriptions
FROM user_data u
JOIN platform_data p
    ON u.User_ID = p.User_ID
GROUP BY p.Platform
ORDER BY Users DESC, Avg_User_Satisfaction DESC;

-- -------------------------------
-- SPENDING GROUP ANALYSIS
-- -------------------------------

SELECT 
    Spending_Group,
    COUNT(*) AS Users,
    ROUND(AVG(Spending), 2) AS Avg_Spending,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement
FROM v_user_segments
GROUP BY Spending_Group
ORDER BY Avg_Satisfaction DESC;

-- -------------------------------
-- SUBSCRIPTION GROUP ANALYSIS
-- -------------------------------

SELECT 
    Subscription_Group,
    COUNT(*) AS Users,
    ROUND(AVG(Subscriptions), 2) AS Avg_Subscriptions,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement
FROM v_user_segments
GROUP BY Subscription_Group
ORDER BY Avg_Satisfaction DESC;

-- -------------------------------
-- AGE GROUP ANALYSIS
-- -------------------------------

SELECT 
    Age_Group,
    COUNT(*) AS Users,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Spending), 2) AS Avg_Spending
FROM v_user_segments
GROUP BY Age_Group
ORDER BY 
    CASE 
        WHEN Age_Group = 'Below 25' THEN 1
        WHEN Age_Group = '25-34' THEN 2
        WHEN Age_Group = '35-44' THEN 3
        ELSE 4
    END;

-- -------------------------------
-- OCCUPATION-WISE ANALYSIS
-- -------------------------------

SELECT 
    Occupation,
    COUNT(*) AS Users,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Spending), 2) AS Avg_Spending
FROM user_data
GROUP BY Occupation
ORDER BY Users DESC, Avg_Satisfaction DESC;

-- -------------------------------
-- GENDER-WISE ANALYSIS
-- -------------------------------

SELECT 
    Gender,
    COUNT(*) AS Users,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Spending), 2) AS Avg_Spending
FROM user_data
GROUP BY Gender
ORDER BY Users DESC;

-- -------------------------------
-- LOYALTY ANALYSIS
-- -------------------------------

SELECT 
    Loyalty,
    COUNT(*) AS Users,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Engagement), 2) AS Avg_Engagement,
    ROUND(AVG(`Switch`), 2) AS Avg_Switching_Intention
FROM user_data
GROUP BY Loyalty
ORDER BY Loyalty;

-- -------------------------------
-- SWITCHING INTENTION ANALYSIS
-- -------------------------------

SELECT 
    Switch_Risk_Group,
    COUNT(*) AS Users,
    ROUND(AVG(`Switch`), 2) AS Avg_Switch_Score,
    ROUND(AVG(Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(AVG(NPS), 2) AS Avg_NPS,
    ROUND(AVG(Loyalty), 2) AS Avg_Loyalty
FROM v_user_segments
GROUP BY Switch_Risk_Group
ORDER BY Avg_Switch_Score DESC;

-- -------------------------------
-- RELATIONSHIP / CORRELATION ANALYSIS
-- -------------------------------

SELECT
    'Engagement vs Satisfaction' AS Relationship,
    ROUND(
        (
            AVG(Engagement * Satisfaction)
            - AVG(Engagement) * AVG(Satisfaction)
        )
        / NULLIF(STDDEV_POP(Engagement) * STDDEV_POP(Satisfaction), 0),
        4
    ) AS Correlation_Value
FROM user_data

UNION ALL

SELECT
    'Loyalty vs Satisfaction' AS Relationship,
    ROUND(
        (
            AVG(Loyalty * Satisfaction)
            - AVG(Loyalty) * AVG(Satisfaction)
        )
        / NULLIF(STDDEV_POP(Loyalty) * STDDEV_POP(Satisfaction), 0),
        4
    ) AS Correlation_Value
FROM user_data

UNION ALL

SELECT
    'Spending vs Satisfaction' AS Relationship,
    ROUND(
        (
            AVG(Spending * Satisfaction)
            - AVG(Spending) * AVG(Satisfaction)
        )
        / NULLIF(STDDEV_POP(Spending) * STDDEV_POP(Satisfaction), 0),
        4
    ) AS Correlation_Value
FROM user_data;

-- -------------------------------
-- ACTIONABLE USER SEGMENT ANALYSIS
-- -------------------------------

SELECT 
    User_ID,
    `Name`,
    Engagement,
    Satisfaction,
    NPS,
    NPS_Type,
    Loyalty,
    `Switch`,
    Spending,
    CASE 
        WHEN Engagement >= 50 AND Satisfaction < 3 THEN 'High Engagement but Low Satisfaction'
        WHEN Engagement < 20 AND NPS <= 6 THEN 'Low Engagement Detractor'
        WHEN NPS >= 9 AND Satisfaction >= 4 THEN 'Strong Advocate'
        WHEN `Switch` >= 8 AND Loyalty <= 2 THEN 'High Churn Risk'
        ELSE 'Normal User'
    END AS User_Action_Segment
FROM user_data
ORDER BY 
    CASE 
        WHEN Engagement >= 50 AND Satisfaction < 3 THEN 1
        WHEN Engagement < 20 AND NPS <= 6 THEN 2
        WHEN `Switch` >= 8 AND Loyalty <= 2 THEN 3
        WHEN NPS >= 9 AND Satisfaction >= 4 THEN 4
        ELSE 5
    END,
    Engagement DESC;

-- -------------------------------
-- TOP USERS BY ENGAGEMENT
-- -------------------------------

SELECT 
    User_ID,
    `Name`,
    Age,
    Gender,
    Occupation,
    Engagement,
    Satisfaction,
    NPS,
    NPS_Type
FROM user_data
ORDER BY Engagement DESC
LIMIT 10;

-- -------------------------------
-- FINAL CHECK
-- -------------------------------

SELECT 
    'Analysis completed successfully' AS Status,
    (SELECT COUNT(*) FROM user_data) AS User_Data_Rows,
    (SELECT COUNT(*) FROM platform_data) AS Platform_Data_Rows,
    (SELECT COUNT(DISTINCT User_ID) FROM user_data) AS Unique_Users,
    (SELECT COUNT(DISTINCT Platform) FROM platform_data) AS Unique_Platforms;