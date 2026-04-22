-- Top 10 districts by literacy
SELECT district_name,
       (literate * 100.0 / population) AS literacy_rate
FROM census
ORDER BY literacy_rate DESC
LIMIT 10;

-- State-wise population
SELECT state_name,
       SUM(population) AS total_population
FROM census
GROUP BY state_name
ORDER BY total_population DESC;

-- Average literacy per state
SELECT state_name,
       AVG(literate * 100.0 / population) AS avg_literacy
FROM census
GROUP BY state_name;