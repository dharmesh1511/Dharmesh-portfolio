from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

from portfolio import views


class PortfolioViewsTests(TestCase):
    def test_home_page_renders_verified_resume_content(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")

        expected_snippets = [
            "Dharmesh Lakum",
            "Python Backend Developer",
            "lakumdharmesh799@gmail.com",
            "+91 7779009972",
            "tel:+917779009972",
            "Call Now",
            "portfolio/images/profile.jpg",
            "portfolio/images/digicampus.jpg",
            "portfolio/images/tiffintrail.jpg",
            "portfolio/images/taxigo.jpg",
            "portfolio/images/contact-email.jpg",
            "portfolio/images/contact-phone.jpg",
            "portfolio/images/contact-github.jpg",
            "portfolio/images/contact-linkedin.jpg",
            "Ahmedabad, Gujarat, India",
            "https://github.com/dharmesh1511",
            "https://www.linkedin.com/in/lakumdharmesh/",
            'target="_blank" rel="noopener noreferrer"',
            "BrainyBeem Technologies",
            "03 July 2026 – Present",
            "Python Backend Developer Training",
            "TOPS Technologies",
            "July 2025 – January 2026",
            "Completed",
            "Python Programming",
            "Django Framework",
            "Django REST Framework",
            "MySQL Database",
            "REST API Development",
            "Authentication",
            "CRUD Operations",
            "Django ORM",
            "DigiCampus",
            "TiffinTrail",
            "TaxiGo",
            "Bachelor of Computer Applications (BCA)",
            "Lokmanya College of Computer Application, Ahmedabad",
            "2022 – 2025",
            "6.2",
            "Gujarati",
            "Hindi",
            "English",
            "Docker (Familiar)",
            "JavaScript (Basic)",
            "Download Resume",
        ]
        for snippet in expected_snippets:
            self.assertIn(snippet, html)

        forbidden_placeholders = [
            "your-email@example.com",
            "your-profile",
            "your-username",
            "Payments planned",
            "Update your college",
        ]
        for placeholder in forbidden_placeholders:
            self.assertNotIn(placeholder, html)

        exp_pos = html.index('id="experience"')
        training_pos = html.index('id="training"')
        projects_pos = html.index('id="projects"')
        self.assertLess(exp_pos, training_pos)
        self.assertLess(training_pos, projects_pos)

    def test_resume_download_fallback_when_pdf_missing(self):
        with TemporaryDirectory() as tmpdir:
            missing_pdf = Path(tmpdir) / "Dharmesh_Lakum_Resume.pdf"
            with patch.object(views, "RESUME_FILE_PATH", missing_pdf):
                response = self.client.get(reverse("resume_download"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("Resume PDF not uploaded yet", response.content.decode("utf-8"))

    def test_resume_download_serves_pdf_when_present(self):
        with TemporaryDirectory() as tmpdir:
            sample_pdf = Path(tmpdir) / "Dharmesh_Lakum_Resume.pdf"
            sample_pdf.write_bytes(b"%PDF-1.4\n%Test\n")
            with patch.object(views, "RESUME_FILE_PATH", sample_pdf):
                response = self.client.get(reverse("resume_download"))
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response["Content-Type"], "application/pdf")
                self.assertIn("Dharmesh_Lakum_Resume.pdf", response["Content-Disposition"])
                response.close()

    def test_static_assets_exist(self):
        self.assertIsNotNone(finders.find("portfolio/css/style.css"))
        self.assertIsNotNone(finders.find("portfolio/js/main.js"))
        self.assertIsNotNone(finders.find("portfolio/images/profile.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/digicampus.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/tiffintrail.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/taxigo.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/contact-email.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/contact-phone.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/contact-github.jpg"))
        self.assertIsNotNone(finders.find("portfolio/images/contact-linkedin.jpg"))
