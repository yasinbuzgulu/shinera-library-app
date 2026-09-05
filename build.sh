#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
# Apply shared migrations first, then migrations for every existing tenant.
python manage.py migrate_schemas --noinput
