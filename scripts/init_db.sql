-- Create databases
CREATE DATABASE airflow;
CREATE DATABASE warehouse;

\c warehouse

-- Create schemas for the warehouse
CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS core;
CREATE SCHEMA IF NOT EXISTS gold;

-- Create raw tables
CREATE TABLE raw.users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE raw.orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES raw.users(id),
    status VARCHAR(50) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Note: In a real ELT pipeline, these tables would be populated via COPY or Airflow ingestion directly from an API or S3.
-- We will populate them with a seed script or just use Airflow to load initial data.
