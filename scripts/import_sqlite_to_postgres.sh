#!/bin/sh
set -eu

source_database=/source/db.sqlite3
transfer_file=/transfer/sqlite-data.json
backup_file="/backups/pre-sqlite-import-$(date +%Y%m%dT%H%M%SZ).dump"

if [ ! -s "$source_database" ]; then
    printf '%s\n' "SQLite source database is missing or empty: $source_database" >&2
    exit 1
fi

pg_dump --format=custom --file="$backup_file" "$DATABASE_URL"

existing_rows=$(psql "$DATABASE_URL" -Atqc \
    "SELECT (SELECT count(*) FROM auth_user) +
            (SELECT count(*) FROM accounts_userprofile) +
            (SELECT count(*) FROM learning_course) +
            (SELECT count(*) FROM learning_question) +
            (SELECT count(*) FROM learning_studytask);")

if [ "$existing_rows" != "0" ]; then
    printf '%s\n' "PostgreSQL already contains application data; backup created at $backup_file. Import stopped." >&2
    exit 1
fi

source_users=$(cd /source && \
    DJANGO_SETTINGS_MODULE=config.settings.dev R2_MEDIA_ENABLED=false \
    python manage.py shell -c "from django.contrib.auth import get_user_model; print(get_user_model().objects.count())" | tail -n 1)

cd /source
DJANGO_SETTINGS_MODULE=config.settings.dev R2_MEDIA_ENABLED=false \
    python manage.py dumpdata --natural-foreign --natural-primary \
    --exclude contenttypes --exclude auth.Permission --indent 2 --output "$transfer_file"

cd /app
DJANGO_SETTINGS_MODULE=config.settings.prod python manage.py loaddata "$transfer_file"

site_domain=${DJANGO_ALLOWED_HOSTS%%,*}
SITE_DOMAIN="$site_domain" DJANGO_SETTINGS_MODULE=config.settings.prod \
    python manage.py shell -c "import os; from django.conf import settings; from django.contrib.sites.models import Site; from allauth.socialaccount.models import SocialApp; site = Site.objects.get(pk=settings.SITE_ID); site.domain = os.environ['SITE_DOMAIN']; site.name = os.environ['SITE_DOMAIN']; site.save(update_fields=['domain', 'name']); [app.sites.add(site) for app in SocialApp.objects.all()]"

target_users=$(DJANGO_SETTINGS_MODULE=config.settings.prod \
    python manage.py shell -c "from django.contrib.auth import get_user_model; print(get_user_model().objects.count())" | tail -n 1)
sites=$(DJANGO_SETTINGS_MODULE=config.settings.prod \
    python manage.py shell -c "from django.contrib.sites.models import Site; print(Site.objects.count())" | tail -n 1)
google_social_apps=$(DJANGO_SETTINGS_MODULE=config.settings.prod \
    python manage.py shell -c "from allauth.socialaccount.models import SocialApp; print(SocialApp.objects.filter(provider='google').count())" | tail -n 1)

if [ "$source_users" != "$target_users" ]; then
    printf '%s\n' "SQLite import user-count mismatch: source=$source_users target=$target_users" >&2
    exit 1
fi

printf '%s\n' "SQLite import verified: users=$target_users sites=$sites google_social_apps=$google_social_apps backup=$backup_file"
