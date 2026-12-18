"""Refresh teacher rows in MySQL to match seed_teachers.py (run after updating sample data)."""

from app import create_app
from extensions import db
from models import Teacher
from seed_teachers import SAMPLE_TEACHERS


def main():
    app = create_app()
    with app.app_context():
        Teacher.query.delete()
        db.session.commit()
        for row in SAMPLE_TEACHERS:
            db.session.add(Teacher(**row))
        db.session.commit()
        print(f"Synced {len(SAMPLE_TEACHERS)} teachers (Egyptian sample data).")


if __name__ == "__main__":
    main()