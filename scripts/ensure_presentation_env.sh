#!/bin/sh
set -eu

environment_file=.env.presentation

if [ -f "$environment_file" ]; then
    printf '%s\n' "$environment_file already exists; preserving it."
    exit 0
fi

missing=""
for key in \
    DJANGO_SECRET_KEY \
    CLOUDFLARE_TUNNEL_TOKEN \
    R2_ACCOUNT_ID \
    R2_ACCESS_KEY_ID \
    R2_SECRET_ACCESS_KEY \
    R2_BUCKET_NAME \
    R2_ENDPOINT_URL \
    R2_PUBLIC_BASE_URL \
    QUESTION_IMAGE_R2_BUCKET_NAME; do
    if ! awk -F= -v key="$key" '$1 == key && length($2) > 0 { found = 1 } END { exit !found }' .env; then
        missing="$missing $key"
    fi
done

if [ -n "$missing" ]; then
    printf '%s\n' "Missing or empty values in .env:$missing" >&2
    exit 1
fi

postgres_password=$(openssl rand -hex 32)
redis_password=$(openssl rand -hex 32)
umask 077
cat >"$environment_file" <<EOF
POSTGRES_DB=studytrack
POSTGRES_USER=studytrack
POSTGRES_PASSWORD=$postgres_password
DATABASE_URL=postgresql://studytrack:$postgres_password@postgres:5432/studytrack
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_DB=1
REDIS_USERNAME=
REDIS_PASSWORD=$redis_password
DJANGO_SETTINGS_MODULE=config.settings.prod
DJANGO_ALLOWED_HOSTS=test.studytrack.fun,localhost,127.0.0.1
DJANGO_CSRF_TRUSTED_ORIGINS=https://test.studytrack.fun
R2_MEDIA_ENABLED=true
EOF

printf '%s\n' "Created $environment_file with new PostgreSQL and Redis credentials."
