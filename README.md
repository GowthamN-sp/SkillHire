# SkillHire

A modern Django-based job board platform connecting skilled workers with employers. This platform enables job posting, applications, worker profiles, and real-time notifications.

## 🎯 Features

- **User Roles**: Worker and Employer profiles
- **Job Management**: Create, edit, and manage job postings
- **Applications**: Apply for jobs and track applications
- **Saved Jobs**: Bookmark jobs for later review
- **Employer Dashboard**: Manage postings and view applicants
- **Worker Dashboard**: View applied and saved jobs
- **Real-time Notifications**: Get notified of job opportunities and applications
- **User Authentication**: Secure signup and login with role-based access
- **Profile Management**: Edit user profiles with profile images

## 🛠 Tech Stack

**Backend:**
- Django 5.0+
- Python 3.10+
- SQLite (development) / PostgreSQL (production)

**Frontend:**
- HTML5
- CSS3 (with Skeleton.css framework)
- JavaScript (vanilla)

**Deployment:**
- Gunicorn (WSGI server)
- WhiteNoise (static file serving)
- Render.com (cloud hosting)

**Additional Libraries:**
- Pillow (image handling)
- python-decouple (environment management)
- psycopg2-binary (PostgreSQL adapter)
- dj-database-url (database URL parsing)

## 📋 Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Virtual environment (recommended)
- Git

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/GowthamN-sp/SkillHire.git
cd SkillHire
```

### 2. Create and Activate Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root (use `.env.example` as a template):

```bash
cp .env.example .env
```

Edit `.env` and update the values:
```
SECRET_KEY=your-actual-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

To generate a secure SECRET_KEY:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Create a Superuser (Admin)

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

Admin panel: `http://127.0.0.1:8000/admin`

## 📁 Project Structure

```
SkillHire/
├── accounts/          # User authentication and profiles
├── jobs/              # Job postings and applications
├── notifications/     # Notification system
├── config/            # Django configuration
│   ├── settings/
│   │   ├── base.py    # Shared settings
│   │   ├── dev.py     # Development settings
│   │   └── prod.py    # Production settings
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── static/            # Static files (CSS, JS)
├── templates/         # HTML templates
├── media/             # User uploads
├── manage.py
├── requirements.txt
├── .env.example       # Environment template
├── Procfile           # Render deployment
└── build.sh           # Build script
```

## 🔐 Security Considerations

- **Never commit** `.env` file with real secrets
- Use `.env.example` for documenting required variables
- Keep `SECRET_KEY` secure and unique per environment
- Use strong database passwords in production
- Enable HTTPS in production (configured in `prod.py`)
- Django security middleware enabled by default

## 🌐 Deployment (Render.com)

### Prerequisites
- Render.com account
- GitHub repository connected

### Deployment Steps

1. **Push to GitHub:**
   ```bash
   git push origin main
   ```

2. **Connect to Render:**
   - Go to [Render Dashboard](https://dashboard.render.com)
   - Create new Web Service
   - Connect your GitHub repository
   - Configure environment variables in Render dashboard:
     ```
     SECRET_KEY=<your-secure-key>
     DEBUG=False
     ALLOWED_HOSTS=your-domain.onrender.com
     DATABASE_URL=<your-postgres-url>
     EMAIL_HOST_USER=<your-email>
     EMAIL_HOST_PASSWORD=<your-app-password>
     ```

3. **Build Settings:**
   - Build Command: `./build.sh`
   - Start Command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 2`

### Database Setup (Production)

Create a PostgreSQL instance on Render:
1. Create new Database
2. Copy the `DATABASE_URL`
3. Add it to environment variables
4. Run migrations on the deployed app

## 📝 Development Workflow

### Running Tests

```bash
python manage.py test
```

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files

```bash
python manage.py collectstatic --noinput
```

### Interactive Shell

```bash
python manage.py shell
```

## 🐛 Troubleshooting

### Module Not Found Errors
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`

### Database Errors
- Delete `db.sqlite3` if corrupted
- Run `python manage.py migrate`

### Static Files Not Loading
- Run `python manage.py collectstatic`
- Check `STATIC_ROOT` and `STATIC_URL` settings

### SECRET_KEY Error
- Verify `.env` file exists and has `SECRET_KEY` value
- Check `.env` is in the project root directory

## 📊 App Overview

### Accounts App
- User registration and authentication
- Role-based access (Worker/Employer)
- Profile management with image uploads
- User signals for post-save operations

### Jobs App
- Job CRUD operations
- Application tracking
- Saved jobs functionality
- Employer dashboard
- Worker dashboard with applied/saved jobs

### Notifications App
- Real-time notification tracking
- Context processors for template integration
- Notification count display

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/YourFeature`
3. Commit changes: `git commit -m 'Add YourFeature'`
4. Push to branch: `git push origin feature/YourFeature`
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Gowdham N**

- GitHub: [@GowthamN-sp](https://github.com/GowthamN-sp)
- Repository: [SkillHire](https://github.com/GowthamN-sp/SkillHire)

## 🙏 Acknowledgments

- Django Framework
- Skeleton.css for responsive design
- WhiteNoise for static file serving
- Render.com for hosting

## 📞 Support

For issues, questions, or suggestions:
1. Check the [GitHub Issues](https://github.com/GowthamN-sp/SkillHire/issues)
2. Create a new issue with detailed information
3. Contact via email

---

**Last Updated:** 2026-06-09

**Status:** Active Development ✅
