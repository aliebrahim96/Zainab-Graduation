"""Replace portal tables with sample data from seed_portal_data.py."""

from app import create_app
from extensions import db
from models import ClassSchedule, Exam, StudentEvaluation
from seed_portal_data import build_portal_samples


def main():
    app = create_app()
    with app.app_context():
        StudentEvaluation.query.delete()
        Exam.query.delete()
        ClassSchedule.query.delete()
        db.session.commit()
        schedules, exams, evaluations = build_portal_samples()
        for row in schedules:
            db.session.add(ClassSchedule(**row))
        for row in exams:
            db.session.add(Exam(**row))
        for row in evaluations:
            db.session.add(StudentEvaluation(**row))
        db.session.commit()
        print("Portal data synced (schedules, exams, evaluations).")


if __name__ == "__main__":
    main()