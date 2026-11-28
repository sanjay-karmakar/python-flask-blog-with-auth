from dns import renderer
from flask_wtf import FlaskForm
from flask_ckeditor import CKEditorField

from wtforms import StringField, PasswordField, SubmitField, DateTimeField
from wtforms.validators import DataRequired, URL, Email, Length
from wtforms.widgets import DateTimeLocalInput

from datetime import date, datetime


# WTForm for creating a blog post
class CreatePostForm(FlaskForm):
    title = StringField(label="Blog Post Title", validators=[DataRequired()])
    subtitle = StringField(label="Subtitle", validators=[DataRequired()])
    date = DateTimeField(
        label="Date & Time",
        format="%Y-%m-%dT%H:%M",
        widget=DateTimeLocalInput(),
        default=datetime.now,
        render_kw={"step": "1"},
        validators=[DataRequired()]
    )
    img_url = StringField(label="Blog Image URL", validators=[DataRequired(), URL()])
    body = CKEditorField(label="Blog Content", validators=[DataRequired()])
    submit = SubmitField("Submit Post")


# TODO: Create a RegisterForm to register new users
class RegistrationForm(FlaskForm):
    name = StringField(label="Name", validators=[DataRequired()])
    email = StringField(label="Email", validators=[DataRequired(), Email()])
    password = PasswordField(label="Password", validators=[DataRequired(), Length(min=8)])
    submit = SubmitField(label="Sign Me Up!")


# TODO: Create a LoginForm to login existing users
class LoginForm(FlaskForm):
    email = StringField(label="Email", validators=[DataRequired(), Email()])
    password = PasswordField(label="Password", validators=[DataRequired()])
    submit = SubmitField(label="Let Me In!")


# TODO: Create a CommentForm so users can leave comments below posts
class CommentForm(FlaskForm):
    text = CKEditorField(label="Blog Comment", validators=[DataRequired()])
    submit = SubmitField(label="Add Comment!")