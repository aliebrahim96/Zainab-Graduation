"""Phase 6 — automated checks for pages, forms, auth, i18n, and database."""

import re
import unittest
from werkzeug.security import check_password_hash

from app import app
from extensions import db
from models import ContactMessage, Teacher, User
from translations import UI


def extract_csrf(html: str) -> str:
    match = re.search(r'name="csrf_token"[^>]*value="([^"]+)"', html)
    if not match:
        raise AssertionError("CSRF token not found in form page")
    return match.group(1)


class SiteTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.app.config.update({"WTF_CSRF_ENABLED": True, "TESTING": True})
        self.client = self.app.test_client()
        self.ctx = self.app.app_context()
        self.ctx.push()

    def tearDown(self):
        self.ctx.pop()

    def test_default_language_is_arabic(self):
        with self.client as c:
            with c.session_transaction() as sess:
                sess.pop("lang", None)
            response = c.get("/")
            self.assertIn(b'dir="rtl"', response.data)
            self.assertIn("مدرسة المستقبل".encode("utf-8"), response.data)

    def test_public_pages_return_200_en(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "en"
        for path in ["/", "/about", "/teachers", "/contact", "/login", "/register"]:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200, path)

    def test_public_pages_return_200_ar(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "ar"
        for path in ["/", "/about", "/teachers", "/contact"]:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200, path)
                self.assertIn(b'dir="rtl"', response.data)

    def test_teachers_loaded_from_mysql(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "en"
        count = Teacher.query.count()
        self.assertGreaterEqual(count, 1, "Expected sample teachers in database")
        response = self.client.get("/teachers")
        first = Teacher.query.order_by(Teacher.name_en).first()
        self.assertIn(first.name_en.encode(), response.data)

    def test_teachers_arabic_fields(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "ar"
        teacher = Teacher.query.first()
        response = self.client.get("/teachers")
        self.assertIn(teacher.name_ar.encode("utf-8"), response.data)

    def test_contact_form_saves_message(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "en"
        before = ContactMessage.query.count()
        get_resp = self.client.get("/contact")
        token = extract_csrf(get_resp.data.decode())
        post_resp = self.client.post(
            "/contact",
            data={
                "csrf_token": token,
                "name": "QA Tester",
                "email": "qa.tester@example.com",
                "subject": "Phase 6 test",
                "message": "Automated contact form submission test.",
            },
            follow_redirects=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        self.assertIn(b"Thank you", post_resp.data)
        after = ContactMessage.query.count()
        self.assertEqual(after, before + 1)

    def test_contact_validation_rejects_short_message(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "en"
        get_resp = self.client.get("/contact")
        token = extract_csrf(get_resp.data.decode())
        post_resp = self.client.post(
            "/contact",
            data={
                "csrf_token": token,
                "name": "QA",
                "email": "qa@example.com",
                "subject": "Hi",
                "message": "short",
            },
            follow_redirects=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        self.assertIn(b"at least 10", post_resp.data.lower())

    def test_registration_login_logout_flow(self):
        email = "phase6.flow@example.com"
        User.query.filter_by(email=email).delete()
        db.session.commit()

        with self.client.session_transaction() as sess:
            sess["lang"] = "en"

        reg_page = self.client.get("/register")
        token = extract_csrf(reg_page.data.decode())
        reg_resp = self.client.post(
            "/register",
            data={
                "csrf_token": token,
                "full_name": "Phase Six",
                "email": email,
                "phone": "+20 10 9876 5432",
                "password": "testpass123",
                "confirm_password": "testpass123",
            },
            follow_redirects=False,
        )
        self.assertEqual(reg_resp.status_code, 302)
        self.assertTrue(reg_resp.headers["Location"].endswith("/login"))

        user = User.query.filter_by(email=email).one()
        self.assertTrue(check_password_hash(user.password_hash, "testpass123"))

        dup_page = self.client.get("/register")
        token = extract_csrf(dup_page.data.decode())
        dup_resp = self.client.post(
            "/register",
            data={
                "csrf_token": token,
                "full_name": "Dup",
                "email": email,
                "phone": "1",
                "password": "testpass123",
                "confirm_password": "testpass123",
            },
            follow_redirects=True,
        )
        self.assertIn(b"already registered", dup_resp.data.lower())

        login_page = self.client.get("/login")
        token = extract_csrf(login_page.data.decode())
        bad_login = self.client.post(
            "/login",
            data={"csrf_token": token, "email": email, "password": "wrong"},
            follow_redirects=True,
        )
        self.assertIn(b"Invalid email or password", bad_login.data)

        token = extract_csrf(self.client.get("/login").data.decode())
        good_login = self.client.post(
            "/login",
            data={"csrf_token": token, "email": email, "password": "testpass123"},
            follow_redirects=False,
        )
        self.assertEqual(good_login.status_code, 302)
        home = self.client.get("/")
        self.assertIn(b"Phase Six", home.data)

        logout = self.client.get("/logout", follow_redirects=True)
        self.assertEqual(logout.status_code, 200)
        with self.client.session_transaction() as sess:
            self.assertNotIn("user_id", sess)

        User.query.filter_by(email=email).delete()
        db.session.commit()

    def test_language_persists_after_navigation(self):
        self.client.get("/language/ar", headers={"Referer": "http://127.0.0.1:5000/contact"})
        teachers = self.client.get("/teachers")
        self.assertIn(b'dir="rtl"', teachers.data)
        about = self.client.get("/about")
        self.assertIn("مدرسة المستقبل".encode("utf-8"), about.data)

    def test_health_and_db_check(self):
        health = self.client.get("/health").get_json()
        self.assertEqual(health.get("database"), "connected")
        db_check = self.client.get("/db-check").get_json()
        self.assertGreaterEqual(db_check.get("teachers_count", 0), 1)

    def test_flash_messages_translated_ar(self):
        with self.client.session_transaction() as sess:
            sess["lang"] = "ar"
        get_resp = self.client.get("/contact")
        token = extract_csrf(get_resp.data.decode())
        post_resp = self.client.post(
            "/contact",
            data={
                "csrf_token": token,
                "name": "مختبر",
                "email": "ar.test@example.com",
                "subject": "اختبار",
                "message": "رسالة اختبارية للتحقق من اللغة العربية.",
            },
            follow_redirects=True,
        )
        success_ar = UI["ar"]["flash_contact_success"].encode("utf-8")
        self.assertIn(success_ar, post_resp.data)

    def test_responsive_viewport_meta_on_pages(self):
        for path in ["/", "/about", "/teachers", "/contact"]:
            resp = self.client.get(path)
            self.assertIn(b'name="viewport"', resp.data)


if __name__ == "__main__":
    unittest.main()