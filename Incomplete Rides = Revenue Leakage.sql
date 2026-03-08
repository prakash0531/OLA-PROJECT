SELECT
    incomplete_rides_reason,
    COUNT(*) AS total_incomplete_rides
FROM ola_july_rides
WHERE incomplete_rides = 'Yes'
GROUP BY incomplete_rides_reason
ORDER BY total_incomplete_rides DESC;
