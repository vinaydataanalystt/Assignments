-- ============================================================================
-- SQL Assignment 2: Primary/Foreign Keys, Relationships, Aggregate, String & Date Functions
-- Topics: PRIMARY KEY, FOREIGN KEY, COUNT, SUM, AVG, MIN, MAX, GROUP BY, HAVING,
--         String Functions, Date Functions
-- ============================================================================

DROP TABLE IF EXISTS Employees;
DROP TABLE IF EXISTS Departments;

CREATE TABLE Departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL,
    location VARCHAR(50)
);

CREATE TABLE Employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(80) NOT NULL,
    dept_id INT,
    salary DECIMAL(10,2),
    hire_date DATE,
    FOREIGN KEY (dept_id) REFERENCES Departments(dept_id)
);

INSERT INTO Departments VALUES
(10, 'Data Science', 'Bengaluru'),
(20, 'Engineering', 'Hyderabad'),
(30, 'Analytics', 'Mumbai'),
(40, 'HR', 'Delhi');

INSERT INTO Employees VALUES
(101, 'Rahul Sharma', 10, 95000, '2023-03-15'),
(102, 'Aman Kumar', 10, 82000, '2024-01-10'),
(103, 'Riya Singh', 20, 110000, '2022-07-01'),
(104, 'Sneha Patel', 30, 78000, '2024-06-20'),
(105, 'Karthik Rao', 10, 105000, '2021-11-05'),
(106, 'Neha Verma', 30, 88000, '2023-09-12'),
(107, 'Arjun Nair', 20, 98000, '2023-04-18');

-- 1. Aggregate Functions with GROUP BY and HAVING
SELECT
    d.dept_name,
    COUNT(e.emp_id) AS employee_count,
    SUM(e.salary) AS total_payroll,
    ROUND(AVG(e.salary), 2) AS avg_salary,
    MIN(e.salary) AS min_salary,
    MAX(e.salary) AS max_salary
FROM Departments d
JOIN Employees e ON d.dept_id = e.dept_id
GROUP BY d.dept_name
HAVING AVG(e.salary) > 80000
ORDER BY avg_salary DESC;

-- 2. String Functions (UPPER, LOWER, LENGTH, SUBSTR)
SELECT
    emp_name,
    UPPER(emp_name) AS name_upper,
    LENGTH(emp_name) AS name_length,
    SUBSTR(emp_name, 1, 5) AS short_name
FROM Employees;

-- 3. Date Extraction (Hiring year & month)
SELECT
    emp_name,
    hire_date,
    SUBSTR(hire_date, 1, 4) AS hire_year,
    SUBSTR(hire_date, 6, 2) AS hire_month
FROM Employees
ORDER BY hire_date;
