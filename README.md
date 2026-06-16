# Compass - Startup Research Agent

An AI-powered Django platform that helps founders validate startup ideas, analyze competitors, discover market trends, and generate investor-ready research reports. Compass combines generative AI with structured data analysis to provide comprehensive startup research in minutes.

## 🎯 Overview

Compass is a full-stack application that automates the research process for startup founders and investors. Users can create research projects, and the system uses AI to generate:
- **Competitor Analysis**: Direct and indirect competitor identification
- **Market Trends**: Emerging opportunities and market shifts
- **SWOT Analysis**: Strengths, weaknesses, opportunities, and threats
- **Executive Reports**: Comprehensive markdown reports ready for investor pitch decks

## ✨ Key Features

- **AI-Powered Research**: Integration with OpenAI (GPT-4o-mini) and Anthropic (Claude 3.5 Sonnet)
- **Async Task Queue**: Celery + Redis for non-blocking research execution
- **JWT Authentication**: Secure token-based API authentication
- **RESTful API**: Full DRF-based API with browsable documentation
- **Real-time Dashboard**: Live research progress tracking and analytics
- **Demo Data Support**: Mock AI client for testing without API keys
- **Docker Support**: Containerized setup for both local dev and production
- **Multi-environment Config**: Local (SQLite) and production (PostgreSQL) settings

## 🏗️ Tech Stack

### Backend
- **Framework**: Django 5.1.15 with Django REST Framework 3.15.2
- **Auth**: Django Allauth + SimpleJWT (djangorestframework-simplejwt 5.5.1)
- **Task Queue**: Celery 5.6.3 + Redis
- **Database**: SQLite (local dev) / PostgreSQL (production)
- **Python**: 3.13.1

### Frontend
- **Template Engine**: Django Templates
- **Styling**: Tailwind CSS (CDN)
- **Dashboard**: Real-time research metrics and project management UI

### AI Providers
- OpenAI (gpt-4o-mini)
- Anthropic (claude-3-5-sonnet)
- Mock client (for development/testing)

### Infrastructure
- Docker & Docker Compose
- Gunicorn + Nginx (production ready)

## 📋 Prerequisites

- **Python 3.13+**: Download from [python.org](https://www.python.org/)
- **Git**: For cloning the repository
- **Redis** (optional): For production; local dev uses mock task execution
- **API Keys** (optional):
  - OpenAI API key for gpt-4o-mini
  - Anthropic API key for claude-3-5-sonnet

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/kritisinghrajput/Compass.git
cd Compass
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
# Copy example env file
cp .env.example .env

# Edit .env with your configuration (or leave as defaults for local dev)
```

Example `.env`:
```
# Django
DEBUG=True
DJANGO_SECRET_KEY=your-secret-key-here

# AI Providers (optional - leave blank to use mock client)
OPENAI_API_KEY=
ANTHROPIC_API_KEY=

# Default AI provider (choices: openai, anthropic, mock)
DEFAULT_AI_PROVIDER=mock

# Celery (optional for local dev)
CELERY_BROKER_URL=redis://localhost:6379/0
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

The application will be available at **http://127.0.0.1:8000/**

## 🧪 Running with Demo Data

A demo user and startup project are automatically created on first run. Log in with:

- **Email**: demo@startupagent.local
- **Password**: DemoPass123!
- **Project**: Acme AI Coach

The demo uses the mock AI client to generate realistic research data without requiring API keys.

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/me/` - Get current user profile

### Research Projects
- `GET /api/research/projects/` - List all projects
- `POST /api/research/projects/` - Create new project
- `GET /api/research/projects/{id}/` - Get project details
- `POST /api/research/projects/{id}/start_research/` - Launch research

### Analysis Results
- `GET /api/analysis/competitors/` - List competitors
- `GET /api/analysis/trends/` - List market trends
- `GET /api/analysis/swot/` - Get SWOT analysis
- `GET /api/reports/` - List executive reports

## 🌐 Web Interface

- **Dashboard**: `http://127.0.0.1:8000/` - Real-time research metrics and project overview
- **Admin**: `http://127.0.0.1:8000/admin/` - Django admin panel (requires superuser)
- **Browser Login**: `http://127.0.0.1:8000/accounts/login/` - Traditional login form

## 🛠️ Configuration

### Local Development (`config/settings/local.py`)
- SQLite database at `db.sqlite3`
- DEBUG mode enabled
- Mock AI client for testing

### Production (`config/settings/production.py`)
- PostgreSQL database
- DEBUG mode disabled
- Real AI provider enforcement

### Switching Settings
```bash
# Set environment variable before running
export DJANGO_SETTINGS_MODULE=config.settings.local
python manage.py runserver
```

## 📁 Project Structure

```
Compass/
├── apps/
│   ├── accounts/          # User authentication & profiles
│   ├── research/          # Research project management
│   ├── analysis/          # Competitor, trends, SWOT analysis
│   ├── reports/           # Executive report generation
│   ├── dashboard/         # Web dashboard & metrics
│   ├── ai/                # AI client abstraction
│   └── common/            # Shared utilities & middleware
├── config/
│   ├── settings/
│   │   ├── base.py        # Shared Django settings
│   │   ├── local.py       # Local dev settings (SQLite)
│   │   └── production.py  # Production settings (PostgreSQL)
│   ├── urls.py            # Main URL routing
│   ├── wsgi.py            # WSGI entry point
│   ├── asgi.py            # ASGI entry point
│   └── celery.py          # Celery configuration
├── templates/             # HTML templates
├── static/                # CSS and static assets
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── docker-compose.yml     # Docker services (PostgreSQL, Redis)
└── Dockerfile             # Container image definition
```

## 🐳 Docker Setup

### Build and Run with Docker

```bash
# Build image
docker build -t compass .

# Run with docker-compose (includes PostgreSQL + Redis)
docker-compose up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Access at http://localhost:8000
```

## 🧬 Celery Task Execution

For async research task execution in production:

```bash
# Terminal 1: Start Celery worker
celery -A config worker -l info

# Terminal 2: Start Celery beat (scheduler)
celery -A config beat -l info

# Terminal 3: Start Django dev server
python manage.py runserver
```

In local dev mode, tasks execute synchronously without Celery.

## 🔐 Authentication Details

- **Registration**: POST `/api/auth/register/` with email, password, first_name, last_name
- **Login**: POST `/api/auth/login/` returns `access` and `refresh` JWT tokens
- **Token Expiry**: 
  - Access token: 15 minutes
  - Refresh token: 1 day
- **API Requests**: Include `Authorization: Bearer <access_token>` header

## 📊 Dashboard Metrics

The dashboard displays:
- **Total Projects**: Count of all research projects
- **Active Reports**: Count of completed research executions
- **Total Competitors**: Aggregated competitor database count
- **Market Trends**: Real-time trend tracking
- **SWOT Analysis**: Strength/weakness/opportunity/threat summary

## 🚨 Troubleshooting

### Database Connection Error
If you get `psycopg.OperationalError: failed to resolve 'db'`:
- You're using production settings with local execution
- Solution: Ensure `DJANGO_SETTINGS_MODULE=config.settings.local` is set

### Mock AI Client Not Generating Data
- Verify `DEFAULT_AI_PROVIDER=mock` in `.env`
- Check `apps/ai/client.py` for mock payload generation
- Ensure research pipeline called all services (competitor, trends, SWOT)

### Port Already in Use
```bash
# Use different port
python manage.py runserver 8001
```

## 📝 Environment Variables Reference

| Variable | Default | Purpose |
|----------|---------|---------|
| DEBUG | False | Django debug mode |
| DJANGO_SECRET_KEY | *required* | Django secret key |
| DEFAULT_AI_PROVIDER | mock | AI provider (openai/anthropic/mock) |
| OPENAI_API_KEY | empty | OpenAI API credentials |
| ANTHROPIC_API_KEY | empty | Anthropic API credentials |
| CELERY_BROKER_URL | memory | Celery message broker |
| DATABASE_URL | sqlite | Database connection string |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit changes (`git commit -am 'Add feature'`)
4. Push to branch (`git push origin feature/your-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👨‍💼 Support

For issues, questions, or feature requests, please open a GitHub issue or contact the maintainers.

---

**Last Updated**: June 2026  
**Status**: ✅ Production Ready
