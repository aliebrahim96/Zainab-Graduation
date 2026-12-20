"""
Create database tables via SQLAlchemy and seed sample data if tables are empty.

Usage (with venv active and MySQL running in XAMPP):

    python init_db.py
"""

from app import create_app
from extensions import db
from models import ClassSchedule, Exam, StudentEvaluation, Teacher
from seed_portal_data import build_portal_samples
from seed_teachers import SAMPLE_TEACHERS


def _seed_portal():
    if ClassSchedule.query.count() > 0:
        return
    schedules, exams, evaluations = build_portal_samples()
    for row in schedules:
        db.session.add(ClassSchedule(**row))
    for row in exams:
        db.session.add(Exam(**row))
    for row in evaluations:
        db.session.add(StudentEvaluation(**row))
    db.session.commit()
    print(f"Seeded portal data: {len(schedules)} schedule rows, {len(exams)} exams, {len(evaluations)} evaluations.")


def main():
    app = create_app()
    with app.app_context():
        db.create_all()
        if Teacher.query.count() == 0:
            for row in SAMPLE_TEACHERS:
                db.session.add(Teacher(**row))
            db.session.commit()
            print(f"Seeded {len(SAMPLE_TEACHERS)} teachers.")
        else:
            print("Teachers already present — skipping seed.")
        _seed_portal()
        print("Database tables are ready.")


if __name__ == "__main__":
    main()