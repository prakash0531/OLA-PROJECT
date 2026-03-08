ALTER TABLE ola_july_rides
ADD COLUMN booking_status_clean VARCHAR(30);
UPDATE ola_july_rides
SET booking_status_clean =
    CASE
        WHEN booking_status = 'Success' THEN 'Completed'
        WHEN booking_status IN ('Canceled By Customer', 'Canceled By Driver') THEN 'Cancelled'
        ELSE booking_status
    END;
SELECT
    canceled_rides_by_driver AS reason,
    COUNT(*) AS total_cancellations
FROM ola_july_rides
WHERE booking_status_clean = 'Cancelled'
  AND canceled_rides_by_driver IS NOT NULL
GROUP BY reason
ORDER BY total_cancellations DESC;
