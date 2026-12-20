from datetime import datetime, timezone

from extensions import db


def _utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(30), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=_utc_now)

    def __repr__(self):
        return f"<User {self.email}>"


class Teacher(db.Model):
    __tablename__ = "teachers"

    id = db.Column(db.Integer, primary_key=True)
    name_en = db.Column(db.String(120), nullable=False)
    name_ar = db.Column(db.String(120), nullable=False)
    subject_en = db.Column(db.String(100), nullable=False)
    subject_ar = db.Column(db.String(100), nullable=False)
    qualification = db.Column(db.String(200), nullable=False)
    image = db.Column(db.String(255), nullable=False, default="images/teachers/placeholder.jpg")
    bio_en = db.Column(db.Text, nullable=False)
    bio_ar = db.Column(db.Text, nullable=False)

    def name_for(self, lang: str) -> str:
        return self.name_ar if lang == "ar" else self.name_en

    def subject_for(self, lang: str) -> str:
        return self.subject_ar if lang == "ar" else self.subject_en

    def bio_for(self, lang: str) -> str:
        return self.bio_ar if lang == "ar" else self.bio_en

    def __repr__(self):
        return f"<Teacher {self.name_en}>"


class ContactMessage(db.Model):
    __tablename__ = "contact_messages"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=_utc_now)

    def __repr__(self):
        return f"<ContactMessage {self.email}>"


class ClassSchedule(db.Model):
    __tablename__ = "class_schedules"

    id = db.Column(db.Integer, primary_key=True)
    stage = db.Column(db.String(20), nullable=False, index=True)
    day_en = db.Column(db.String(20), nullable=False)
    day_ar = db.Column(db.String(20), nullable=False)
    period_number = db.Column(db.Integer, nullable=False)
    subject_en = db.Column(db.String(100), nullable=False)
    subject_ar = db.Column(db.String(100), nullable=False)
    time_slot = db.Column(db.String(30), nullable=False)
    room = db.Column(db.String(50), nullable=False, default="—")

    def day_for(self, lang: str) -> str:
        return self.day_ar if lang == "ar" else self.day_en

    def subject_for(self, lang: str) -> str:
        return self.subject_ar if lang == "ar" else self.subject_en


class Exam(db.Model):
    __tablename__ = "exams"

    id = db.Column(db.Integer, primary_key=True)
    stage = db.Column(db.String(20), nullable=False, index=True)
    subject_en = db.Column(db.String(100), nullable=False)
    subject_ar = db.Column(db.String(100), nullable=False)
    exam_date = db.Column(db.Date, nullable=False)
    exam_time = db.Column(db.String(20), nullable=False)
    location_en = db.Column(db.String(120), nullable=False)
    location_ar = db.Column(db.String(120), nullable=False)

    def subject_for(self, lang: str) -> str:
        return self.subject_ar if lang == "ar" else self.subject_en

    def location_for(self, lang: str) -> str:
        return self.location_ar if lang == "ar" else self.location_en


class StudentEvaluation(db.Model):
    __tablename__ = "student_evaluations"

    id = db.Column(db.Integer, primary_key=True)
    stage = db.Column(db.String(20), nullable=False, index=True)
    title_en = db.Column(db.String(150), nullable=False)
    title_ar = db.Column(db.String(150), nullable=False)
    eval_date = db.Column(db.Date, nullable=False)
    weight = db.Column(db.String(20), nullable=False, default="—")
    description_en = db.Column(db.String(255), nullable=False)
    description_ar = db.Column(db.String(255), nullable=False)

    def title_for(self, lang: str) -> str:
        return self.title_ar if lang == "ar" else self.title_en

    def description_for(self, lang: str) -> str:
        return self.description_ar if lang == "ar" else self.description_en