SELECT
    ROUND(AVG(driver_ratings), 2) AS avg_driver_rating,
    ROUND(AVG(customer_rating), 2) AS avg_customer_rating
FROM ola_july_rides
