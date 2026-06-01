#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python manage.py migrate
python manage.py collectstatic --noinput

if [ "$RENDER_SEED_DATA" = "true" ]; then
  python manage.py shell -c "exec(open('seed_data.py').read())"
fi
