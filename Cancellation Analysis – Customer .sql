SELECT
    canceled_rides_by_customer AS reason,
    COUNT(*) AS total_cancellations
FROM ola_july_rides
WHERE booking_status = 'Canceled By Customer'
  AND canceled_rides_by_customer IS NOT NULL
GROUP BY reason
ORDER BY total_cancellations DESC;

