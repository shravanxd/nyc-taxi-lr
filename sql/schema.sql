CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pickup_hour INTEGER,
    pickup_day INTEGER,
    trip_distance REAL,
    duration_min REAL,
    speed_mph REAL,
    Airport_fee REAL,
    congestion_surcharge REAL,
    cbd_congestion_fee REAL,
    PULocationID INTEGER,
    DOLocationID INTEGER,
    passenger_count REAL,
    predicted_fare REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
