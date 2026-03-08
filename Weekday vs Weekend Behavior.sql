SELECT
    CASE
        WHEN EXTRACT(DOW FROM ride_date) IN (0,6) THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    COUNT(*) AS total_rides,
    ROUND(AVG(booking_value), 2) AS avg_fare
FROM ola_july_rides
GROUP BY day_type;
