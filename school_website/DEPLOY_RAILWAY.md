# Deploy Future School on Railway

Minimum production setup for this Flask app. **Do not commit `.env` or paste credentials into the repo.**

## Railway project settings

| Setting | Value |
|---------|--------|
| **Root Directory** | `school_website` |
| **Start command** | From `Procfile` / `railway.toml` (Gunicorn on `0.0.0.0:$PORT`) |

Railway sets **`PORT`** automatically — do not hardcode `5001` in production.

## 1. Create services

1. New project → **Deploy from GitHub** → select `Zainab-Graduation`.
2. Set **Root Directory** to `school_website`.
3. Add **MySQL** (Railway plugin). Link it to the web service.

## 2. Environment variables (Railway → Variables)

| Variable | Required | Notes |
|----------|----------|--------|
| `SECRET_KEY` | Yes | Long random string (sessions / CSRF) |
| `DATABASE_URL` | Yes | Usually injected when MySQL is linked |
| `FLASK_ENV` | Recommended | `production` |
| `PORT` | No | Set by Railway |

Optional aliases supported in code: `MYSQL_URL`, `MYSQL_PUBLIC_URL`.

`DATABASE_URL` may look like `mysql://user:pass@host:port/railway`. The app converts it to `mysql+pymysql://...` and adds `charset=utf8mb4` for Arabic.

**Local development** still defaults to port **5001** when `PORT` is unset.

## 3. Initialize database (first deploy)

**Option A — Python (matches models + seeds teachers if empty):**

In Railway → service → **Run** (one-time) or temporarily set deploy **release command**:

```bash
python init_db.py
```

**Option B — SQL file:**

Import `database/schema.sql` using a MySQL client connected to Railway’s MySQL (connection details from the MySQL service → Connect).

`init_db.py` uses SQLAlchemy `create_all()` (same tables as `schema.sql`). Use **one** method on a fresh database.

## 4. Deploy

Push to `main`; Railway builds from `requirements.txt` (includes **Gunicorn**) and starts:

```text
gunicorn app:app --bind 0.0.0.0:$PORT ...
```

Generate a **public URL** in Railway → Networking.

## 5. Static files & templates

- Templates: `templates/` (Jinja2, unchanged).
- Assets: `static/css`, `static/js`, `static/images` (served by Flask via `/static/...`).
- Teacher images: paths like `images/teachers/teacher1.svg` under `static/`.

No code changes needed for paths; ensure the repo includes `static/` and `templates/`.

## 6. Local development (unchanged)

```bash
cd school_website
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# XAMPP MySQL + PORT=5001 in .env
python app.py
```

Open http://127.0.0.1:5001

## 7. Checklist after deploy

- [ ] `/health` → `"database": "connected"`
- [ ] `/` loads in Arabic (default)
- [ ] `/teachers` shows staff from MySQL
- [ ] Contact / register / login work
- [ ] `SECRET_KEY` is set (not the dev default)

## Troubleshooting

| Issue | Action |
|-------|--------|
| Build fails | Root Directory must be `school_website` |
| DB disconnected | Link MySQL service; verify `DATABASE_URL` |
| 502 / timeout | Check deploy logs; MySQL reachable; run `init_db.py` |
| CSRF / session errors | Set a strong `SECRET_KEY` in Railway variables |