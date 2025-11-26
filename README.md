# NYC Yellow Taxi Fare Prediction

A complete end to end machine learning project built using the official NYC TLC Yellow Taxi trip records. This repository demonstrates how to clean a real world dataset, train a regression model, deploy it through a FastAPI service, and log predictions into a SQLite database.

The project is designed as a compact yet realistic weekend project that covers data engineering, machine learning, deployment, and API development.

---

## Project Overview

This project takes one month of NYC Yellow Taxi trip data, extracts relevant features, builds a linear regression model to predict taxi fares, and exposes the model through an API. Every prediction request is logged into a SQLite database so that usage can be tracked and analyzed later.

The dataset used comes from the NYC Taxi and Limousine Commission and contains trip timestamps, distances, locations, surcharges, and several other fields.

The workflow includes

1. Data loading and cleaning
2. Exploratory analysis
3. Feature engineering
4. Training a linear regression model
5. Saving the model
6. Building a prediction API using FastAPI
7. Logging predictions into SQLite
8. Optional user interface and deployment steps

---

## Repository Structure

```
nyc-taxi-lr/
│
├── app/
│   main.py               FastAPI application
│   model.pkl             Trained regression model
│   features.json         Feature list used during model training
│
├── data/
│   yellow_tripdata_2025-10.parquet
│   yellow_tripdata_2025-10.parquet_cleaned.parquet
│
├── notebooks/
│   01_cleaning_eda.ipynb
│   02_training_linear_regression.ipynb
│
├── sql/
│   schema.sql            Database schema
│   taxi.db               SQLite database
│
├── check_model.py        Quick script to test model loading
├── README.md
└── requirements.txt
```

---

## Dataset

The project uses the publicly available NYC TLC Yellow Taxi trip records. The dataset contains fields such as pickup and dropoff times, trip distance, passenger count, locations, surcharges, taxes, and total fare. Only realistic and clean rows are used to ensure the model performs well.

---

## Model

The model is a linear regression trained to predict the fare_amount using selected numeric features such as trip distance, trip duration, pickup hour, pickup day, and congestion or airport fees. The goal is to build a simple but reliable baseline model suitable for deployment and demonstration.

---

## FastAPI Service

The FastAPI app exposes a single endpoint

POST /predict_fare

It accepts the feature values as JSON, performs a prediction using the trained model, and logs the request and prediction to the SQLite database. This allows the ML model to function as a live service and enables simple analytics based on the logged predictions.

Run the server with

```
uvicorn app.main:app --reload
```

After starting the service, the interactive API documentation is available at

```
http://127.0.0.1:8000/docs
```

---

## SQL Logging

The project uses SQLite for lightweight local storage. The schema includes fields for all prediction inputs along with the predicted fare and a timestamp. Every API call is stored for later exploration or validation.

Initialize the database with

```
sqlite3 sql/taxi.db < sql/schema.sql
```

---

## Notebooks

The notebooks folder contains two main files.
The first notebook focuses on loading, cleaning, exploring, and preparing the taxi dataset.
The second notebook handles feature creation, model training, evaluation, and saving the trained model.

They serve as a complete walkthrough of the ML workflow.

---

## Requirements

All dependencies are listed in requirements.txt. Install them with

```
pip install -r requirements.txt
```

---

## Purpose of the Project

This project is designed as a compact, realistic machine learning pipeline that uses real data and delivers an actual deployed service. It is meant to be a portfolio piece that demonstrates practical data science skills, including cleaning messy data, performing feature engineering, training a regression model, deploying a model, and linking an API to a database.
