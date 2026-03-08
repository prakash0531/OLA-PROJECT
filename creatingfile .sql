 DROP TABLE IF EXISTS ola_july_rides;

CREATE TABLE ola_july_rides (
    ride_date TIMESTAMP,              -- CSV: Date (2024-07-26 14:00:00)
    ride_time TIME,                   -- CSV: Time (14:00:00)
    booking_id VARCHAR(50),
    booking_status VARCHAR(50),
    customer_id VARCHAR(50),
    vehicle_type VARCHAR(50),
    pickup_location TEXT,
    drop_location TEXT,
    v_tat NUMERIC,                    -- MUST be v_tat (not vtat)
    c_tat NUMERIC,                    -- MUST be c_tat (not ctat)
    canceled_rides_by_customer TEXT,
    canceled_rides_by_driver TEXT,
    incomplete_rides VARCHAR(20),
    incomplete_rides_reason TEXT,
    booking_value NUMERIC,
    payment_method VARCHAR(30),
    ride_distance NUMERIC,
    driver_ratings NUMERIC,
    customer_rating NUMERIC,
    vehicle_images TEXT,
    unnamed_20 TEXT
);
SELECT COUNT(*) FROM ola_july_rides;
