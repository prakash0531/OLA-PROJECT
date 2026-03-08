SELECT
    payment_method,
    ROUND(SUM(booking_value), 2) AS total_revenue
FROM ola_july_rides
WHERE TRIM(LOWER(booking_status)) = 'completed'
GROUP BY payment_method
ORDER BY total_revenue DESC;


SELECT
    payment_method,
    ROUND(SUM(booking_value), 2) AS total_revenue
FROM ola_july_rides
WHERE booking_status = 'Success'
GROUP BY payment_method
ORDER BY total_revenue DESC;
