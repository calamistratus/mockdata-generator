#!/bin/sh

echo "Waiting for Postgres..."

sleep 5

echo "Running migrations..."
alembic upgrade head

echo "Starting app..."
python main.py