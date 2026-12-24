#!/bin/bash
set -eu
export DATA_DIR=/data
umask 077
if [ ! -s /data/django.key ]; then
    python -c 'import secrets; print(secrets.token_urlsafe(64))' > /data/django.key
fi
export DJANGO_SECRET_KEY="$(cat /data/django.key)"
python manage.py migrate --noinput
if [ -z "${VISION_URL:-}" ]; then
    ollama serve &
    server=$!
    trap 'kill "$server" 2>/dev/null || true' EXIT
    for i in {1..60}; do
        ollama list >/dev/null 2>&1 && break
        sleep 1
    done
    ollama list
    if ! ollama show qwen3-vl:4b >/dev/null 2>&1; then
        ollama pull qwen3-vl:4b
    fi
fi
exec gunicorn Firefighter.wsgi:application --bind 0.0.0.0:8000 --workers 1 --threads 4 --timeout 0

