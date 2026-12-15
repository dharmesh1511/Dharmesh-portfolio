from pathlib import Path

from django.conf import settings
from django.http import FileResponse
from django.shortcuts import render

RESUME_FILENAME = "Dharmesh_Lakum_Resume.pdf"
RESUME_FILE_PATH = (
    Path(settings.BASE_DIR)
    / "portfolio"
    / "static"
    / "portfolio"
    / "files"
    / RESUME_FILENAME
)


def _get_portfolio_context():
    """Return verified resume data for the portfolio templates."""
    resume_available = RESUME_FILE_PATH.is_file()
    return {
        "profile": {
            "name": "Dharmesh Lakum",
            "title": "Python Backend Developer",
            "email": "lakumdharmesh799@gmail.com",
            "phone": "+91 7779009972",
            "phone_href": "+917779009972",
            "location": "Ahmedabad, Gujarat, India",
            "linkedin": "https://www.linkedin.com/in/lakumdharmesh/",
            "github": "https://github.com/dharmesh1511",
        },
        "summary": [
            "Python Backend Developer (Django, Django REST Framework) currently interning at BrainyBeem Technologies.",
            "Built three full-stack Django projects featuring role-based access, Razorpay payments, OTP verification and map-based booking.",
            "Experienced in designing REST APIs, authentication and database-driven applications with PostgreSQL, MySQL and Django ORM.",
            "Seeking a Junior Backend Developer role to build scalable and secure APIs.",
        ],
        "skill_categories": [
            {
                "icon": "Py",
                "title": "Core Backend",
                "items": [
                    "Python",
                    "Django",
                    "Django REST Framework",
                    "REST APIs",
                    "Authentication",
                    "Django ORM",
                ],
            },
            {
                "icon": "DB",
                "title": "Databases",
                "items": [
                    "PostgreSQL",
                    "MySQL",
                    "SQLite",
                ],
            },
            {
                "icon": "Ops",
                "title": "Tools & Platforms",
                "items": [
                    "Git",
                    "GitHub",
                    "Postman",
                    "VS Code",
                    "PythonAnywhere",
                    "Docker (Familiar)",
                ],
            },
            {
                "icon": "UI",
                "title": "Frontend",
                "items": [
                    "HTML",
                    "CSS",
                    "Bootstrap",
                    "JavaScript (Basic)",
                ],
            },
            {
                "icon": "C++",
                "title": "Other Languages",
                "items": [
                    "C",
                    "C++",
                ],
            },
        ],
        "experiences": [
            {
                "type": "Experience",
                "position": "Python Backend Developer Intern",
                "organization": "BrainyBeem Technologies",
                "location": "Ahmedabad, Gujarat",
                "duration": "03 July 2026 – Present",
                "highlights": [
                    "Developing Django web applications and building REST APIs using Django REST Framework.",
                    "Implementing authentication, role-based access control and CRUD operations.",
                    "Managing PostgreSQL databases through Django ORM, including models and queries.",
                    "Collaborating using Git and GitHub for version control and code management.",
                ],
                "description": "",
            },
        ],
        "trainings": [
            {
                "title": "Python Backend Developer Training",
                "institute": "TOPS Technologies",
                "location": "Ahmedabad",
                "duration": "July 2025 – January 2026",
                "status": "Completed",
                "topics": [
                    "Python Programming",
                    "Django Framework",
                    "Django REST Framework",
                    "MySQL Database",
                    "REST API Development",
                    "Authentication",
                    "CRUD Operations",
                    "Django ORM",
                ],
            },
        ],
        "projects": [
            {
                "number": "01",
                "visual_class": "visual-campus",
                "visual_tag": "01 / CAMPUS PLATFORM",
                "name": "DigiCampus",
                "category": "Digital Campus Management Platform",
                "description": (
                    "Digital campus management platform built with Python and Django, "
                    "supporting dedicated Student, Teacher and Admin workflows."
                ),
                "technologies": ["Python", "Django"],
                "features": [
                    "Separate Student, Teacher and Admin modules.",
                    "Courses and learning materials management.",
                    "Assignment management.",
                    "Student–Teacher collaboration.",
                    "Communication and learning progress workflows.",
                    "Administrative task management.",
                ],
                # Add actual URLs when available; buttons only render when non-empty.
                "github_url": "",
                "demo_url": "",
            },
            {
                "number": "02",
                "visual_class": "visual-food",
                "visual_tag": "02 / MEAL SUBSCRIPTION",
                "name": "TiffinTrail",
                "category": "Home-Cooked Meal Subscription Platform",
                "description": (
                    "Home-cooked meal subscription platform connecting customers with home "
                    "chefs, complete with Razorpay payments and OTP verification."
                ),
                "technologies": ["Python", "Django", "SQLite3", "Bootstrap", "JavaScript"],
                "features": [
                    "Connects customers with home chefs.",
                    "Daily meal subscriptions.",
                    "Role-based access.",
                    "Meal management.",
                    "Subscription functionality.",
                    "Order management.",
                    "Razorpay payment integration.",
                    "OTP verification.",
                ],
                "github_url": "",
                "demo_url": "",
            },
            {
                "number": "03",
                "visual_class": "visual-taxi",
                "visual_tag": "03 / TAXI BOOKING",
                "name": "TaxiGo",
                "category": "Online Taxi Booking System",
                "description": (
                    "Online taxi booking system featuring separate Customer, Driver and "
                    "Admin modules, map-based location search and Razorpay payments."
                ),
                "technologies": ["Python", "Django", "SQLite3", "Bootstrap", "JavaScript"],
                "features": [
                    "Separate Customer, Driver and Admin modules.",
                    "Ride booking.",
                    "Booking management.",
                    "Fare calculation.",
                    "Map-based location search.",
                    "Route calculation.",
                    "Razorpay payment integration.",
                ],
                "github_url": "",
                "demo_url": "",
            },
        ],
        "education": {
            "degree": "Bachelor of Computer Applications (BCA)",
            "college": "Lokmanya College of Computer Application, Ahmedabad",
            "duration": "2022 – 2025",
            "cgpa": "6.2",
        },
        "languages": [
            {"name": "Gujarati", "level": "Fluent"},
            {"name": "Hindi", "level": "Fluent"},
            {"name": "English", "level": "Basic Proficiency"},
        ],
        "resume_available": resume_available,
        "resume_filename": RESUME_FILENAME,
        "resume_relative_path": f"portfolio/static/portfolio/files/{RESUME_FILENAME}",
    }


def home(request):
    """Render the main portfolio page."""
    return render(request, "portfolio/home.html", _get_portfolio_context())


def resume_download(request):
    """Serve the PDF resume if present, or show a printable resume & upload guide."""
    if RESUME_FILE_PATH.is_file():
        return FileResponse(
            RESUME_FILE_PATH.open("rb"),
            as_attachment=True,
            filename=RESUME_FILENAME,
            content_type="application/pdf",
        )
    return render(request, "portfolio/resume_preview.html", _get_portfolio_context())
