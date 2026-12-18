from flask_wtf import FlaskForm
from wtforms import EmailField, PasswordField, StringField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError

from models import User
from translations import get_ui_strings, normalize_lang


def _m(lang: str) -> dict:
    return get_ui_strings(normalize_lang(lang))


def ContactForm(lang: str = "ar"):
    msg = _m(lang)

    class _ContactForm(FlaskForm):
        name = StringField(
            msg["form_name"],
            validators=[DataRequired(message=msg["val_name_required"]), Length(max=120)],
        )
        email = EmailField(
            msg["form_email"],
            validators=[
                DataRequired(message=msg["val_email_required"]),
                Email(message=msg["val_email_invalid"]),
                Length(max=120),
            ],
        )
        subject = StringField(
            msg["form_subject"],
            validators=[DataRequired(message=msg["val_subject_required"]), Length(max=200)],
        )
        message = TextAreaField(
            msg["form_message"],
            validators=[
                DataRequired(message=msg["val_message_required"]),
                Length(min=10, max=5000, message=msg["val_message_min"]),
            ],
        )

    return _ContactForm


def RegistrationForm(lang: str = "ar"):
    msg = _m(lang)

    class _RegistrationForm(FlaskForm):
        full_name = StringField(
            msg["form_full_name"],
            validators=[DataRequired(message=msg["val_full_name_required"]), Length(max=120)],
        )
        email = EmailField(
            msg["form_email"],
            validators=[
                DataRequired(message=msg["val_email_required"]),
                Email(message=msg["val_email_invalid"]),
                Length(max=120),
            ],
        )
        phone = StringField(
            msg["form_phone"],
            validators=[DataRequired(message=msg["val_phone_required"]), Length(max=30)],
        )
        password = PasswordField(
            msg["form_password"],
            validators=[
                DataRequired(message=msg["val_password_required"]),
                Length(min=8, max=128, message=msg["val_password_min"]),
            ],
        )
        confirm_password = PasswordField(
            msg["form_confirm_password"],
            validators=[
                DataRequired(message=msg["val_confirm_required"]),
                EqualTo("password", message=msg["val_passwords_match"]),
            ],
        )

        def validate_email(self, field):
            email = field.data.strip().lower()
            if User.query.filter_by(email=email).first():
                raise ValidationError(msg["val_email_duplicate"])

    return _RegistrationForm


def LoginForm(lang: str = "ar"):
    msg = _m(lang)

    class _LoginForm(FlaskForm):
        email = EmailField(
            msg["form_email"],
            validators=[
                DataRequired(message=msg["val_email_required"]),
                Email(message=msg["val_email_invalid"]),
            ],
        )
        password = PasswordField(
            msg["form_password"],
            validators=[DataRequired(message=msg["val_login_password_required"])],
        )

    return _LoginForm