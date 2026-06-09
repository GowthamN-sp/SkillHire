#!/usr/bin/env bash
# build.sh
# Render runs this script every time you deploy.
# Make it executable: chmod +x build.sh

set -o errexit  # exit immediately if any command fails

# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Collect static files (CSS, JS, images → staticfiles/)
python manage.py collectstatic --no-input

# 3. Apply any pending database migrations
python manage.py migrate

# 4. (Optional) Create a superuser non-interactively if not exists
# Useful for first deploy. Remove after first deploy for security.
# python manage.py shell -c "
# from django.contrib.auth.models import User
# if not User.objects.filter(username='admin').exists():
#     User.objects.create_superuser('admin', 'admin@example.com', 'ChangeMe123!')
#     print('Superuser created.')
# "