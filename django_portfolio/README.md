# Django Portfolio (Tailwind CSS)

A responsive, database-backed version of the portfolio. Everything visible on the
site — projects, certificates/achievements, skills, roles, wishlist and your profile —
is editable from the Django admin. Visitors can submit feedback/reviews, which you
approve in the admin before they appear publicly.

The original static GitHub Pages site in the repo root is untouched.

## Features

- **Admin panel** (`/admin/`) for:
  - Profile: bio, photo, CV, contact details, social links, home counters
  - Projects: title, description, tech tags, image, live/source links
  - Achievements: certificate photo, PDF, YouTube/Vimeo video, verification link
  - Skill groups and skills (inline editing)
  - Education/roles timeline and wishlist
  - Feedback/reviews with one-click approval
- Moderated feedback form with spam honeypot
- Responsive Tailwind UI, dark theme, animated hero, scroll reveals
- Local development: SQLite + local uploads (zero config)
- Vercel: Postgres via `DATABASE_URL`, uploads via Cloudinary via `CLOUDINARY_URL`

## Local setup

```bash
cd django_portfolio
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_demo         # optional: load your current portfolio content
python manage.py createsuperuser   # admin login
python manage.py runserver
```

Open http://127.0.0.1:8000 and http://127.0.0.1:8000/admin/.

### Tailwind CSS

The compiled stylesheet is committed at `static/css/tailwind.css`, so no Node
setup is needed to run the site. After editing templates or classes:

```bash
npm install
npm run build       # or: npm run watch
```

## Adding content from the admin

1. Go to `/admin/` and sign in with your superuser.
2. **Profile** — edit the single profile row (photo, CV, about, links, counters).
3. **Projects** — click *Add project*. Paste the live link from your YouTube/Vercel demo.
4. **Achievements** — click *Add achievement*. Choose kind, upload a certificate
   image/PDF, or paste a YouTube/Vimeo URL — it becomes a playable embed.
5. **Feedback & reviews** — new submissions wait here. Tick *is approved* (or use
   the "Approve selected reviews" action) to publish them on the site.
6. **Sort order** controls position; lower numbers appear first.

## Deploy to Vercel

1. In Vercel, import the repository and set **Root Directory** to `django_portfolio`.
2. Add a Postgres database (Vercel Marketplace/Neon/Supabase). Vercel sets
   `DATABASE_URL` for you.
3. Add a Cloudinary account and set `CLOUDINARY_URL` (format
   `cloudinary://API_KEY:API_SECRET@CLOUD_NAME`). This is required because Vercel's
   filesystem cannot store uploaded images/videos/PDFs.
4. Set environment variables:

   | Variable | Example | Notes |
   | --- | --- | --- |
   | `DJANGO_SECRET_KEY` | long random string | Generate with `python -c "import secrets; print(secrets.token_urlsafe(50))"` |
   | `DJANGO_DEBUG` | `0` | Never deploy with debug on |
   | `DJANGO_ALLOWED_HOSTS` | `your-domain.com` | Comma separated; `.vercel.app` is allowed by default |
   | `DJANGO_CSRF_ORIGINS` | `https://your-domain.com` | Comma separated, include `https://` |
   | `DATABASE_URL` | from your Postgres provider | Also accepts `POSTGRES_URL` / `POSTGRES_URL_NON_POOLING`; SQLite is only for local dev |
   | `CLOUDINARY_URL` | from Cloudinary dashboard | Enables uploads |
   | `DJANGO_ADMIN_USERNAME` | `Ishtiyaq` | Optional: creates admin user during build |
   | `DJANGO_ADMIN_PASSWORD` | strong password | Optional, required with the username above |
   | `DJANGO_ADMIN_EMAIL` | you@example.com | Optional |

   `build.py` runs `migrate`, `seed_demo`, and (if the two variables above are set)
   creates the admin user automatically on every Vercel build.

5. Deploy. Vercel detects Django from `manage.py`, runs `collectstatic`, and serves
   static files from its CDN.
6. Run migrations once against the production database, then create your admin user:

   ```bash
   vercel env pull .env.local       # manage.py automatically loads this file
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py seed_demo       # optional first-time content
   ```

   `manage.py` loads both `.env` and `.env.local`, so these commands target the
   same Postgres database your Vercel deployment uses.
7. Visit `/admin/`, add your content, and the public page updates immediately.

> Media note: with `CLOUDINARY_URL` set, uploads go to Cloudinary and are served over
> HTTPS. Without it, uploads are written to `media/` — fine locally, but they will
> disappear on Vercel because the filesystem is read-only/ephemeral.
