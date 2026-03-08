
SELECT
    customer_id,
    COUNT(*) AS total_rides,
    ROUND(SUM(booking_value), 2) AS total_spent
FROM ola_july_rides
WHERE booking_status = 'Success'
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;
