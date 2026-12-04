-- ============================================================================
-- SQL Assignment 1: Database Schema Creation & CRUD Operations
-- Topics: CREATE TABLE, INSERT, SELECT, DISTINCT, ORDER BY, LIMIT,
--         Logical Operators (AND/OR/NOT), UPDATE, DELETE
-- ============================================================================

DROP TABLE IF EXISTS Collections;
DROP TABLE IF EXISTS Movies;

CREATE TABLE Movies (
    movie_id INT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    genre VARCHAR(50),
    release_year INT,
    rating DECIMAL(3,1),
    language VARCHAR(30)
);

INSERT INTO Movies (movie_id, title, genre, release_year, rating, language) VALUES
(1, '3 Idiots', 'Drama', 2009, 8.4, 'Hindi'),
(2, 'KGF Chapter 2', 'Action', 2022, 8.3, 'Kannada'),
(3, 'RRR', 'Action', 2022, 7.8, 'Telugu'),
(4, 'Dangal', 'Sports', 2016, 8.3, 'Hindi'),
(5, 'Kantara', 'Thriller', 2022, 8.2, 'Kannada'),
(6, 'Drishyam', 'Thriller', 2015, 8.2, 'Hindi'),
(7, 'Baahubali 2', 'Action', 2017, 8.2, 'Telugu'),
(8, 'Chhichhore', 'Drama', 2019, 8.3, 'Hindi');

-- 1. Select all movies ordered by rating (highest first), top 5
SELECT title, genre, release_year, rating
FROM Movies
ORDER BY rating DESC, release_year DESC
LIMIT 5;

-- 2. Distinct genres available in the database
SELECT DISTINCT genre FROM Movies ORDER BY genre;

-- 3. Logical Operators (AND, OR, NOT): Action or Thriller movies released after 2016 with rating >= 8.0
SELECT title, genre, release_year, rating
FROM Movies
WHERE (genre = 'Action' OR genre = 'Thriller')
  AND release_year > 2016
  AND rating >= 8.0;

-- 4. UPDATE statement: Update rating of RRR to 8.0
UPDATE Movies
SET rating = 8.0
WHERE movie_id = 3;

-- 5. DELETE statement: Remove movies with rating below 7.5 (demonstration)
DELETE FROM Movies
WHERE rating < 7.5;

SELECT * FROM Movies;
