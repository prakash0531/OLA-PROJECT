UPDATE ola_july_rides
SET customer_rating = NULL
WHERE customer_rating = 0;

UPDATE ola_july_rides
SET driver_ratings = NULL
WHERE driver_ratings = 0;

