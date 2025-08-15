#!/bin/bash
set -e

echo "Waiting for PostgreSQL to be ready..."
sleep 15

echo "Running migrations..."
python manage.py makemigrations
# Create static directory if it doesn't exist
mkdir -p /app/static

python manage.py collectstatic --noinput


python manage.py migrate

# echo "Seeding database..."
# python manage.py seed_data

echo "Starting Django server..."
exec python manage.py runserver 0.0.0.0:8000