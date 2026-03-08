UPDATE ola_july_rides
SET payment_method = 'Unknown'
WHERE payment_method IS NULL;
