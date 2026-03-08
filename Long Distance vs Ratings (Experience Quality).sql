SELECT
    CASE
        WHEN ride_distance <= 5 THEN 'Short'
        WHEN ride_distance <= 15 THEN 'Medium'
        ELSE 'Long'
    END AS ride_category,
    ROUND(AVG(customer_rating), 2) AS avg_rating
FROM ola_july_rides
GROUP BY ride_category;
