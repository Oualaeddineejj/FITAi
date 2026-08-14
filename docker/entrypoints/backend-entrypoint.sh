#!/bin/sh
set -e
echo "⏳ Attente de PostgreSQL..."
until python -c "import socket,os; s=socket.socket(); s.connect((os.environ.get('POSTGRES_HOST','db'), int(os.environ.get('POSTGRES_PORT','5432'))))" 2>/dev/null; do
  sleep 1
done
echo "✅ Base disponible. Migrations..."
python manage.py migrate --noinput
exec "$@"
