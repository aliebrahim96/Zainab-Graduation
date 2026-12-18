"""
Create database tables via SQLAlchemy and seed teachers if none exist.

Usage (with venv active and MySQL running in XAMPP):

    python init_db.py
"""

from app import create_app
from extensions import db
from models import Teacher
from seed_teachers import SAMPLE_TEACHERS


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
        print("Database tables are ready.")


if __name__ == "__main__":
    main()