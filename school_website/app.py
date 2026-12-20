from datetime import datetime
from urllib.parse import urlparse

from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_wtf.csrf import CSRFProtect
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.security import check_password_hash, generate_password_hash

from config import Config
from extensions import db
from forms import ContactForm, LoginForm, RegistrationForm
from i18n import get_lang, set_lang, template_globals, translate
from models import ClassSchedule, ContactMessage, Exam, StudentEvaluation, Teacher, User
from seed_portal_data import build_portal_samples
from stages import VALID_STAGES, normalize_stage, stage_label

csrf = CSRFProtect()


def _current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return {
        "id": user_id,
        "name": session.get("user_name", "User"),
        "email": session.get("user_email", ""),
    }


def _login_user(user: User):
    lang = get_lang()
    session.clear()
    session["lang"] = lang
    session["user_id"] = user.id
    session["user_name"] = user.full_name
    session["user_email"] = user.email


def _teacher_order_column():
    return Teacher.name_ar if get_lang() == "ar" else Teacher.name_en


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    db.init_app(app)
    csrf.init_app(app)

    @app.context_processor
    def inject_template_context():
        ctx = template_globals()
        ctx["current_year"] = datetime.now().year
        ctx["active_page"] = None
        ctx["current_user"] = _current_user()
        return ctx

    @app.route("/language/<lang_code>")
    def set_language(lang_code):
        set_lang(lang_code)
        referrer = request.referrer
        if referrer:
            ref_host = urlparse(referrer).netloc
            req_host = urlparse(request.host_url).netloc
            if ref_host == req_host:
                return redirect(referrer)
        return redirect(url_for("index"))

    @app.route("/")
    def index():
        featured_teachers = Teacher.query.limit(3).all()
        return render_template(
            "index.html",
            active_page="home",
            featured_teachers=featured_teachers,
        )

    @app.route("/about")
    def about():
        return render_template("about.html", active_page="about")

    @app.route("/admission")
    def admission():
        return render_template("admission.html", active_page="admission")

    @app.route("/student-portal")
    def student_portal():
        if not _current_user():
            flash(translate("flash_portal_login", get_lang()), "warning")
            return redirect(url_for("login", next=url_for("student_portal")))

        lang = get_lang()
        current_stage = normalize_stage(request.args.get("stage"))
        schedules = (
            ClassSchedule.query.filter_by(stage=current_stage)
            .order_by(ClassSchedule.day_en, ClassSchedule.period_number)
            .all()
        )
        exams = (
            Exam.query.filter_by(stage=current_stage)
            .order_by(Exam.exam_date)
            .all()
        )
        evaluations = (
            StudentEvaluation.query.filter_by(stage=current_stage)
            .order_by(StudentEvaluation.eval_date)
            .all()
        )
        stage_labels = {key: stage_label(key, lang) for key in VALID_STAGES}
        return render_template(
            "student_portal.html",
            active_page="student_portal",
            current_stage=current_stage,
            stage_keys=VALID_STAGES,
            stage_labels=stage_labels,
            schedules=schedules,
            exams=exams,
            evaluations=evaluations,
        )

    @app.route("/teachers")
    def teachers():
        staff = Teacher.query.order_by(_teacher_order_column()).all()
        return render_template("teachers.html", active_page="teachers", teachers=staff)

    @app.route("/contact", methods=["GET", "POST"])
    def contact():
        lang = get_lang()
        Form = ContactForm(lang)
        form = Form()
        if form.validate_on_submit():
            try:
                message = ContactMessage(
                    name=form.name.data.strip(),
                    email=form.email.data.strip().lower(),
                    subject=form.subject.data.strip(),
                    message=form.message.data.strip(),
                )
                db.session.add(message)
                db.session.commit()
                flash(translate("flash_contact_success", lang), "success")
                return redirect(url_for("contact"))
            except SQLAlchemyError:
                db.session.rollback()
                flash(translate("flash_contact_error", lang), "danger")
        return render_template("contact.html", active_page="contact", form=form)

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if _current_user():
            return redirect(url_for("index"))

        lang = get_lang()
        Form = RegistrationForm(lang)
        form = Form()
        if form.validate_on_submit():
            user = User(
                full_name=form.full_name.data.strip(),
                email=form.email.data.strip().lower(),
                phone=form.phone.data.strip(),
                password_hash=generate_password_hash(form.password.data),
            )
            try:
                db.session.add(user)
                db.session.commit()
                flash(translate("flash_register_success", lang), "success")
                return redirect(url_for("login"))
            except SQLAlchemyError:
                db.session.rollback()
                flash(translate("flash_register_error", lang), "danger")
        return render_template("register.html", active_page="register", form=form)

    def _safe_next_url():
        nxt = request.form.get("next") or request.args.get("next")
        if nxt and nxt.startswith("/") and not nxt.startswith("//"):
            return nxt
        return None

    @app.route("/login", methods=["GET", "POST"])
    def login():
        next_url = _safe_next_url()
        if _current_user():
            return redirect(next_url or url_for("index"))

        lang = get_lang()
        Form = LoginForm(lang)
        form = Form()
        if form.validate_on_submit():
            email = form.email.data.strip().lower()
            user = User.query.filter_by(email=email).first()
            if user and check_password_hash(user.password_hash, form.password.data):
                _login_user(user)
                flash(translate("flash_welcome_back", lang, name=user.full_name), "success")
                return redirect(next_url or url_for("index"))
            flash(translate("flash_login_invalid", lang), "danger")
        return render_template("login.html", active_page="login", form=form, next_url=next_url)

    @app.route("/logout")
    def logout():
        lang = get_lang()
        session.clear()
        session["lang"] = lang
        flash(translate("flash_logout", lang), "info")
        return redirect(url_for("index"))

    @app.route("/health")
    def health():
        payload = {"status": "ok", "project": "Private School Website", "database": "unknown"}
        try:
            db.session.execute(text("SELECT 1"))
            payload["database"] = "connected"
        except SQLAlchemyError as exc:
            payload["status"] = "degraded"
            payload["database"] = "disconnected"
            payload["database_error"] = str(exc.__cause__ or exc)
        return payload

    @app.route("/db-check")
    def db_check():
        try:
            count = Teacher.query.count()
            lang = get_lang()
            names = [t.name_for(lang) for t in Teacher.query.limit(5).all()]
            return {
                "teachers_count": count,
                "sample_names": names,
                "lang": lang,
            }
        except SQLAlchemyError as exc:
            return {
                "error": "Could not query teachers table.",
                "detail": str(exc.__cause__ or exc),
                "hint": "Start MySQL in XAMPP, create DB, then run python init_db.py or import schema.sql",
            }, 503

    return app


app = create_app()

if __name__ == "__main__":
    import os

    from config import Config

    # Local development only — production uses Gunicorn (see Procfile).
    debug = not Config.is_production()
    host = os.environ.get("FLASK_RUN_HOST", "127.0.0.1")
    app.run(debug=debug, host=host, port=app.config["PORT"])