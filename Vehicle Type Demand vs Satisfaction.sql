SELECT
    vehicle_type,
    COUNT(*) AS total_rides,
    ROUND(AVG(customer_rating), 2) AS avg_customer_rating
FROM ola_july_rides
GROUP BY vehicle_type
ORDER BY total_rides DESC;
