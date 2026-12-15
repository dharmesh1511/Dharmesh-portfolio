# Dharmesh Lakum — Developer Portfolio

A responsive personal portfolio for Dharmesh Lakum (Python Backend Developer) built with Django Templates and Bootstrap 5.

## Run locally (Windows PowerShell)

```powershell
..\venv\Scripts\Activate.ps1
python manage.py runserver
```

Or create a fresh virtual environment:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

Open http://127.0.0.1:8000/

## Adding your resume PDF and profile URLs

1. Place your actual PDF resume at `portfolio/static/portfolio/files/Dharmesh_Lakum_Resume.pdf`.
   - When present, the **Download Resume** buttons in the navigation bar and hero section serve the PDF file directly via `/resume/download/`.
   - When absent, `/resume/download/` renders a printable resume summary page with instructions.
2. Open `portfolio/views.py` to add your verified LinkedIn URL, GitHub URL, and project repository / live demo URLs when available.
3. Set `DEBUG = False`, configure `ALLOWED_HOSTS`, static files, and environment variables before deployment.
