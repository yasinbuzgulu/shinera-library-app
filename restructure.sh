#!/bin/bash
set -e

# Move apps to root
mv library_saas/clients ./clients
mv library_saas/library ./library
mv library_saas/users ./users

# Fix apps.py names
sed -i '' "s/name = 'library_saas.clients'/name = 'clients'/g" clients/apps.py
sed -i '' "s/name = 'library_saas.library'/name = 'library'/g" library/apps.py

# Move url files
mv library_saas/library_saas/urls_public.py ./mysite/urls_public.py
mv library_saas/library_saas/urls_tenant.py ./mysite/urls_tenant.py

# Move other root files if they don't exist
cp -n library_saas/Dockerfile ./Dockerfile || true
cp -n library_saas/docker-compose.yml ./docker-compose.yml || true
cp -n library_saas/build.sh ./build.sh || true
mv library_saas/nginx ./nginx 2>/dev/null || true
mv library_saas/static ./static 2>/dev/null || true

# Update mysite/settings.py
sed -i '' "s/ROOT_URLCONF = 'mysite.urls'/ROOT_URLCONF = 'mysite.urls_tenant'\\nPUBLIC_SCHEMA_URLCONF = 'mysite.urls_public'/g" mysite/settings.py
sed -i '' "s/'library_saas.clients'/'clients'/g" mysite/settings.py
sed -i '' "s/'library_saas.library'/'library'/g" mysite/settings.py
sed -i '' "s/'library_saas.users'/'users'/g" mysite/settings.py

# Remove the old library_saas folder completely
rm -rf library_saas
