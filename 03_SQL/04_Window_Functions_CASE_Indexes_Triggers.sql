-- ============================================================================
-- SQL Assignment 4: Window Functions, CASE Statement, Indexes & Triggers
-- Topics: ROW_NUMBER, RANK, DENSE_RANK, Running Total, LAG/LEAD,
--         CASE WHEN, CREATE INDEX, Triggers
-- ============================================================================

DROP TABLE IF EXISTS Salary_Audit;
DROP TABLE IF EXISTS Sales;

CREATE TABLE Sales (
    sale_id INT PRIMARY KEY,
    city VARCHAR(50),
    category VARCHAR(50),
    sale_date DATE,
    amount DECIMAL(10,2)
);

INSERT INTO Sales VALUES
(1, 'Delhi', 'Electronics', '2026-01-05', 52000),
(2, 'Delhi', 'Furniture', '2026-01-12', 28000),
(3, 'Delhi', 'Electronics', '2026-02-02', 64000),
(4, 'Mumbai', 'Electronics', '2026-01-08', 61000),
(5, 'Mumbai', 'Apparel', '2026-01-19', 19000),
(6, 'Mumbai', 'Electronics', '2026-02-14', 72000),
(7, 'Bengaluru', 'Electronics', '2026-01-11', 74000),
(8, 'Bengaluru', 'Furniture', '2026-02-04', 34000);

-- 1. Window Functions: Rank sales within each city + Running Total
SELECT
    city,
    sale_date,
    category,
    amount,
    ROW_NUMBER() OVER (PARTITION BY city ORDER BY amount DESC) AS row_num,
    RANK() OVER (PARTITION BY city ORDER BY amount DESC) AS sales_rank,
    SUM(amount) OVER (PARTITION BY city ORDER BY sale_date) AS running_city_total
FROM Sales
ORDER BY city, sale_date;

-- 2. CASE Statement: Categorize order size
SELECT
    sale_id,
    city,
    amount,
    CASE
        WHEN amount >= 60000 THEN 'High Value'
        WHEN amount >= 30000 THEN 'Medium Value'
        ELSE 'Standard'
    END AS order_tier
FROM Sales
ORDER BY amount DESC;

-- 3. Index for Query Optimization
CREATE INDEX idx_sales_city_date ON Sales (city, sale_date);

-- 4. Audit Trigger (Standard SQLite / SQL trigger example)
CREATE TABLE Salary_Audit (
    audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_id INT,
    logged_amount DECIMAL(10,2),
    action_note TEXT
);

CREATE TRIGGER trg_after_sale_insert
AFTER INSERT ON Sales
BEGIN
    INSERT INTO Salary_Audit (sale_id, logged_amount, action_note)
    VALUES (NEW.sale_id, NEW.amount, 'New sale recorded');
END;

INSERT INTO Sales VALUES (9, 'Pune', 'Electronics', '2026-02-20', 48000);
SELECT * FROM Salary_Audit;
