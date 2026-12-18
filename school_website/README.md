# Private School Website

A bilingual (English / Arabic) school website built with **Python Flask**, **MySQL (XAMPP)**, **Bootstrap 5**, and **Jinja2**. This is a first-term academic project: six public pages, simple auth, and database-backed features—no admin or student dashboards.

**School name:** Zainab Private School / مدرسة زينب الخاصة

---

## Table of contents

1. [Features](#features)
2. [Technology stack](#technology-stack)
3. [Prerequisites](#prerequisites)
4. [Quick start](#quick-start)
5. [Database setup (XAMPP)](#database-setup-xampp)
6. [Website pages](#website-pages)
7. [Bilingual support](#bilingual-support)
8. [Project structure](#project-structure)
9. [Security](#security)
10. [Design](#design)
11. [Testing](#testing)
12. [Troubleshooting](#troubleshooting)
13. [Deliverables checklist](#deliverables-checklist)
14. [How to present this project](#how-to-present-this-project)

---

## Features

| Feature | Description |
|---------|-------------|
| **Home** | Hero, welcome, mission/vision preview, features, featured teachers, contact strip |
| **About Us** | Introduction, history, mission, vision, goals, values |
| **Teaching Staff** | Teacher cards loaded dynamically from MySQL (bilingual fields) |
| **Contact Us** | School details + contact form saved to `contact_messages` |
| **Registration** | User signup with validation and unique email |
| **Login / Logout** | Session-based auth; welcome message in navbar when logged in |
| **English & Arabic** | Language switcher, RTL for Arabic, translated UI and forms |

**Out of scope (by design):** admin dashboard, student/teacher portals, role-based management systems.

---

## Technology stack

| Layer | Tools |
|-------|--------|
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript, Jinja2 |
| Backend | Python 3, Flask |
| Database | MySQL via XAMPP / phpMyAdmin, PyMySQL, Flask-SQLAlchemy |
| Forms & security | Flask-WTF (CSRF), Werkzeug password hashing |

---

## Prerequisites

- **Python 3.10+**
- **XAMPP** with **MySQL** running
- **phpMyAdmin** (included with XAMPP) for importing SQL (optional)
- Terminal / command prompt

---

## Quick start

```bash
cd school_website
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env`:

- Set a strong `SECRET_KEY` (random string; never commit `.env`).
- Set `DATABASE_URL` to match your MySQL user/password (see below).

Create the database (one time), then start the app:

```bash
# After database is ready (see next section):
python app.py
```

Open **http://127.0.0.1:5000**

**Health checks:**

- http://127.0.0.1:5000/health — Flask + database status  
- http://127.0.0.1:5000/db-check — teacher count from MySQL  

---

## Database setup (XAMPP)

### 1. Start MySQL

Open XAMPP Control Panel → start **MySQL**.

### 2. Connection string

Typical XAMPP (empty root password):

```env
DATABASE_URL=mysql+pymysql://root:@127.0.0.1:3306/school_management
```

With password:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@127.0.0.1:3306/school_management
```

### 3. Create tables and sample data

**Option A — phpMyAdmin (good for demos)**  

1. Go to http://localhost/phpmyadmin  
2. **Import** → choose `database/schema.sql`  
3. This creates database `school_management`, three tables, and four sample teachers.

**Option B — Python**  

1. In phpMyAdmin, create an empty database named `school_management`  
2. Run:

```bash
python init_db.py
```

Creates tables via SQLAlchemy and seeds teachers if the table is empty.

### 4. Database schema

Database name: **`school_management`**

| Table | Purpose |
|-------|---------|
| `users` | Registered accounts (`password_hash`, unique `email`) |
| `teachers` | Staff profiles (`name_en` / `name_ar`, subjects, bios, image path) |
| `contact_messages` | Submissions from the contact form |

Full SQL: `database/schema.sql`

---

## Website pages

| Page | URL | Method | Notes |
|------|-----|--------|--------|
| Home | `/` | GET | Static + featured teachers from DB |
| About Us | `/about` | GET | Localized content from `school_data.py` |
| Teaching Staff | `/teachers` | GET | All teachers from DB |
| Contact Us | `/contact` | GET, POST | POST validates and inserts message |
| Register | `/register` | GET, POST | POST creates user, redirects to login |
| Login | `/login` | GET, POST | POST sets session, redirects home |
| Logout | `/logout` | GET | Clears auth session |
| Language | `/language/en` or `/language/ar` | GET | Sets `session['lang']`, returns to previous page |

---

## Bilingual support

- **Default:** English (`en`).
- **Switcher:** **EN | AR** in the navbar.
- **Session:** `session['lang']` is kept while browsing, including after login/logout.
- **RTL:** Arabic uses `dir="rtl"`, Bootstrap RTL CSS, and **Noto Sans Arabic**.
- **Translations:** UI strings in `translations.py`; templates use `{{ _('key') }}`.
- **Content:** `school_data.py` → `LOCALIZED['en']` and `LOCALIZED['ar']`.
- **Teachers:** Arabic mode uses `name_ar`, `subject_ar`, `bio_ar` from MySQL.

---

## Project structure

```
school_website/
├── app.py                 # Routes, sessions, flash messages
├── config.py              # Settings from environment variables
├── extensions.py          # SQLAlchemy db instance
├── models.py              # User, Teacher, ContactMessage
├── forms.py               # WTForms (contact, register, login)
├── i18n.py                # Language session + translate()
├── translations.py        # EN/AR UI dictionaries
├── school_data.py         # EN/AR static page content
├── init_db.py             # Create tables + seed teachers
├── seed_teachers.py       # Sample teacher rows
├── database/
│   └── schema.sql         # MySQL schema + inserts
├── templates/             # Jinja2 (base, pages, partials)
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── images/            # hero.svg, teachers/
├── tests/
│   └── test_site.py       # Automated integration tests
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Security

| Measure | Implementation |
|---------|----------------|
| Password storage | `werkzeug.security.generate_password_hash` / `check_password_hash` only |
| Secrets | `SECRET_KEY` and `DATABASE_URL` in `.env` (not in git) |
| CSRF | Flask-WTF on all POST forms |
| SQL injection | SQLAlchemy ORM / parameterized queries |
| Duplicate accounts | Unique `email` in DB + form validation |
| Input validation | Server-side WTForms validators |

Never commit `.env` or use the example `SECRET_KEY` in production.

---

## Design

School brand colors (see `static/css/style.css`):

| Color | Hex |
|-------|-----|
| Navy Blue | `#173B67` |
| Blue | `#3B82B8` |
| White | `#FFFFFF` |
| Light Background | `#F7F9FC` |
| Gold Accent | `#E9B95B` |

Layout: shared `templates/base.html`, responsive Bootstrap grid, sticky navbar, card-based sections.

**Teacher photos:** Sample portraits are `static/images/teachers/teacher1.svg` … `teacher4.svg` (replace with real photos and update paths in `schema.sql` / DB if needed).

**Existing database:** If teachers still point to `.jpg` paths, run in phpMyAdmin:

```sql
UPDATE teachers SET image = REPLACE(image, '.jpg', '.svg');
```

---

## Testing

**Requires MySQL running** with schema applied.

```bash
source venv/bin/activate
python -m unittest tests.test_site -v
```

Tests cover: all pages (EN/AR), teachers from DB, contact save/validation, registration/login/logout, language persistence, health endpoints, responsive viewport meta.

**Manual demo checklist**

- [ ] Mobile width — navbar toggler works  
- [ ] EN ↔ AR on each page  
- [ ] Contact form → new row in phpMyAdmin  
- [ ] Register → login → navbar name → logout  

---

## Troubleshooting

| Problem | What to try |
|---------|-------------|
| `database: disconnected` on `/health` | Start MySQL in XAMPP; check `DATABASE_URL` in `.env` |
| `Unknown database` | Import `schema.sql` or create `school_management` and run `init_db.py` |
| No teachers on site | Run `init_db.py` or re-import `schema.sql` |
| CSRF errors | Ensure forms include `{{ form.hidden_tag() }}`; clear cookies |
| Email validation error on pip install | `pip install -r requirements.txt` (includes `email-validator`) |
| Port 5000 in use | Change port in `app.py` or stop the other process |

---

## Deliverables checklist

- [x] Complete Flask application (`app.py` + supporting modules)  
- [x] Six functional pages (Home, About, Teachers, Contact, Register, Login) + Logout  
- [x] MySQL schema `database/schema.sql`  
- [x] Working registration and login (hashed passwords)  
- [x] Dynamic teacher listing  
- [x] Working contact form  
- [x] Arabic and English with RTL/LTR  
- [x] Responsive design (Bootstrap 5 + custom CSS)  
- [x] `requirements.txt`, `.env.example`, `.gitignore`  
- [x] `README.md` (this file)  
- [x] Automated tests in `tests/test_site.py`  

---

## How to present this project

Short talking points for a class demo:

1. **Architecture:** Browser → Flask routes → SQLAlchemy → MySQL; templates render HTML with Jinja2.  
2. **Data flow:** Teachers are read from MySQL; contact messages and users are written on form submit.  
3. **Auth:** Passwords are hashed; Flask `session` stores `user_id` after login—no dashboard, only navbar state.  
4. **i18n:** Language stored in session; dictionaries separate UI text from bilingual school content and teacher DB fields.  
5. **Security:** CSRF tokens on forms, env-based secrets, ORM instead of raw SQL strings.  

**Suggested live demo order:** Home → switch to Arabic → Teachers → Contact (submit) → Register → Login → Logout → show phpMyAdmin tables.

---

## Development phases (completed)

| Phase | Focus |
|-------|--------|
| 1 | Project structure & Flask configuration |
| 2 | MySQL connection, models, `schema.sql` |
| 3 | Home, About, Teachers, Contact pages |
| 4 | Registration, login, logout |
| 5 | English / Arabic, RTL, translations |
| 6 | Automated testing |
| 7 | Final documentation (this README) |

---

*Private School Website — academic project. Built for clarity and easy explanation, not production deployment.*