# Memorial Hub (Django + HTMX + Alpine + Tailwind)

## 1) Project Overview
`memorial_hub` is a respectful memorial website platform where authenticated users can create and manage multiple memorial pages.  
Each memorial supports biography content, memory stories, image/video galleries, and condolence moderation.

Core stack used exactly as requested:
- Backend: Python + Django
- Database: SQLite
- Frontend: Django Templates
- Dynamic interactions: HTMX
- Frontend state: Alpine.js
- Styling: Tailwind CSS (CDN for beginner-friendly setup)
- IDE: Cursor AI
- Dev environment: WSL (commands below)

---

## 2) Folder Structure
```text
memorial_hub/
  accounts/
    forms.py
    urls.py
    views.py
  config/
    settings.py
    urls.py
  memorials/
    admin.py
    forms.py
    models.py
    urls.py
    views.py
    templatetags/
      embed_tags.py
  static/
    css/
      styles.css
  templates/
    base.html
    accounts/
      login.html
      register.html
      profile.html
    memorials/
      home.html
      dashboard.html
      memorial_form.html
      memorial_manage.html
      memorial_public_detail.html
      condolence_list.html
      memorial_delete_confirm.html
    partials/
      memory_list.html
      photo_list.html
      video_list.html
      condolence_table.html
  manage.py
  requirements.txt
```

---

## 3) WSL Setup Commands (Ubuntu on Windows)
```bash
wsl --install -d Ubuntu
wsl
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-venv python3-pip
python3 --version
```

---

## 4) Install Dependencies
```bash
cd ~/projects/memorial_hub
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 5) Create Django Project (reference)
If you want to recreate from scratch:
```bash
django-admin startproject config .
python manage.py startapp accounts
python manage.py startapp memorials
```

---

## 6) First Working Code Run
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- App: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

---

## Feature Checklist Implemented
- Registration, login, logout
- User dashboard with search and per-memorial counts
- Multiple memorials per user
- Memorial create/update/delete
- Draft vs published public access control
- Memory entries (title, story, optional date/photo/video, category)
- Dedicated photo gallery uploads with captions
- Dedicated video uploads (file or URL) with captions
- Public memorial page with timeline, media gallery, condolence form/list
- Condolence moderation (approve/hide/delete) via HTMX
- HTMX dynamic create/delete for memories/photos/videos
- Alpine.js tabs + theme toggle
- Tailwind-powered clean respectful UI
- Admin customizations for all models

## Notes
- Tailwind is loaded via CDN for simplest beginner-friendly workflow.
- Media files are served in development by Django with `MEDIA_URL` and `MEDIA_ROOT`.
