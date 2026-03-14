-- 1. Average car price by company
SELECT company, AVG(car_price_numeric) AS avg_price
FROM cars_analytics
GROUP BY company
ORDER BY avg_price DESC;

-- 2. Average horsepower by company
SELECT company, AVG(horsepower_numeric) AS avg_horsepower
FROM cars_analytics
GROUP BY company
ORDER BY avg_horsepower DESC;

-- 3. Fuel type distribution
SELECT fuel_type, COUNT(*) AS total_cars
FROM cars_analytics
GROUP BY fuel_type
ORDER BY total_cars DESC;

-- 4. Average horsepower by country
SELECT country, AVG(horsepower_numeric) AS avg_horsepower
FROM cars_analytics
GROUP BY country
ORDER BY avg_horsepower DESC;

-- 5. Average price by country
SELECT country, AVG(car_price_numeric) AS avg_price
FROM cars_analytics
GROUP BY country
ORDER BY avg_price DESC;
