#!/usr/bin/env bash   #“Run this file using bash”


set -o errexit #exit on error

python -m pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate