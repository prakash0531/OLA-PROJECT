SELECT
    EXTRACT(HOUR FROM ride_time) AS hour_of_day,
    COUNT(*) AS total_rides
FROM ola_july_rides
GROUP BY hour_of_day
ORDER BY total_rides DESC;
