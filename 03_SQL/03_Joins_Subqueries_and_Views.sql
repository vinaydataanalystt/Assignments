-- ============================================================================
-- SQL Assignment 3: Joins, Subqueries & Views (Movies & Collections Schema)
-- Topics: INNER JOIN, LEFT JOIN, RIGHT JOIN (emulated/native), Subqueries, CREATE VIEW
-- ============================================================================

DROP VIEW IF EXISTS High_Grossing_Movies;
DROP TABLE IF EXISTS Collections;
DROP TABLE IF EXISTS Movies;

CREATE TABLE Movies (
    movie_id INT PRIMARY KEY,
    title VARCHAR(100),
    genre VARCHAR(50),
    release_year INT
);

CREATE TABLE Collections (
    collection_id INT PRIMARY KEY,
    movie_id INT,
    box_office_cr DECIMAL(10,2),
    budget_cr DECIMAL(10,2)
);

INSERT INTO Movies VALUES
(1, '3 Idiots', 'Drama', 2009),
(2, 'KGF Chapter 2', 'Action', 2022),
(3, 'RRR', 'Action', 2022),
(4, 'Kantara', 'Thriller', 2022),
(5, 'Upcoming Indie Film', 'Drama', 2026);

INSERT INTO Collections VALUES
(101, 1, 460.0, 55.0),
(102, 2, 1215.0, 100.0),
(103, 3, 1230.0, 550.0),
(104, 4, 405.0, 16.0),
(105, 99, 150.0, 40.0);

-- 1. INNER JOIN: Movies with matching collection records
SELECT m.title, m.genre, c.box_office_cr, c.budget_cr,
       ROUND(c.box_office_cr - c.budget_cr, 2) AS profit_cr
FROM Movies m
INNER JOIN Collections c ON m.movie_id = c.movie_id;

-- 2. LEFT JOIN: All movies including those without box office records
SELECT m.title, m.genre, c.box_office_cr
FROM Movies m
LEFT JOIN Collections c ON m.movie_id = c.movie_id;

-- 3. Subquery: Movies earning above the average box office collection
SELECT m.title, c.box_office_cr
FROM Movies m
JOIN Collections c ON m.movie_id = c.movie_id
WHERE c.box_office_cr > (SELECT AVG(box_office_cr) FROM Collections);

-- 4. CREATE VIEW for reusable reporting
CREATE VIEW High_Grossing_Movies AS
SELECT m.title, m.genre, m.release_year, c.box_office_cr
FROM Movies m
INNER JOIN Collections c ON m.movie_id = c.movie_id
WHERE c.box_office_cr >= 400.0;

SELECT * FROM High_Grossing_Movies ORDER BY box_office_cr DESC;
