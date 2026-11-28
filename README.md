# Pratik Sharma — Django REST Portfolio

The former Next.js implementation has been migrated to Django 5 and Django REST Framework. Django serves the portfolio and blog pages; the same content is available through a small JSON API. The visual direction follows the existing portfolio: cool paper/ink themes, amber and glacier accents, Space Grotesk/IBM Plex typography, responsive sections, animated reveals, project filters, and contact details.

## Run locally (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

Keep your local configuration in `.env.local` (it is ignored by Git). Open `http://127.0.0.1:8000` (not the former Next.js port 3000). Portfolio content is in `portfolio_app/data.py`. The resume is served from `/static/resume.pdf`.

## REST API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/portfolio/` | Profile, skills, projects, research, education, blog posts |
| GET | `/api/projects/` | Project list; optional `?category=ai` or `?category=web` |
| GET | `/api/projects/<slug>/` | One project |
| POST | `/api/contact/` | Validate and send a contact message |
| POST | `/api/newsletter/` | Validate a newsletter signup |

The contact endpoint sends mail only when SMTP settings are configured. The newsletter endpoint validates the address but needs a mailing provider connected before it can store or deliver subscriptions. The frontend reports that state instead of claiming an unconfigured signup was saved.

Set `SMTP_HOST`, `SMTP_PORT`, `SMTP_SECURE`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM`, and `CONTACT_TO` in `.env.local` to enable contact email. The Django settings also accept the `EMAIL_*` equivalents. Set a private `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and production `DJANGO_ALLOWED_HOSTS` before deploying.

## Deploy with Docker

```powershell
docker compose up --build
```

The site listens on port 8000. For production, mount persistent storage for SQLite or configure a production database, and serve collected static files through a web server/CDN. Django's development server is used for local work; deploy behind a production WSGI/ASGI server for a public site.

## Notes

- `static/portfolio/fonts/` contains self-hosted font files copied from the former dependencies.
- The theme toggle stores the choice in local storage; project filters, blog search/tag filters, responsive navigation, scroll progress, and reveal animations are implemented in small browser scripts.
