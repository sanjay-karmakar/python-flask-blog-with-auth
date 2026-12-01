import os

from dotenv import load_dotenv
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, abort, flash, session, send_from_directory
from flask_bootstrap import Bootstrap5
from flask_ckeditor import CKEditor, CKEditorField

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, DateTime, ForeignKey

from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin, LoginManager, login_required, login_user, logout_user, current_user

from forms import RegistrationForm, LoginForm, CreatePostForm, CommentForm

# Add additional imports
from functools import wraps

# Avatar
import hashlib


'''
Make sure the required packages are installed: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from the requirements.txt for this project.
'''

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY")
ckeditor = CKEditor(app)
Bootstrap5(app)

# TODO: Configure Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)


# Create a user_loader callback
# "user_loader", this callback is used to reload the user object from the user ID stored in the session.
# It should take the str ID of a user, and return the corresponding user object.
@login_manager.user_loader
def load_user(user_id):
	return db.get_or_404(User, user_id)


# CREATE DATABASE
DB_HOST = os.environ.get("DB_HOST")
DB_USER = os.environ.get("DB_USER")
DB_PASS = os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("DB_NAME")


class Base(DeclarativeBase):
	pass


app.config['SQLALCHEMY_DATABASE_URI'] = (
	f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
)
db = SQLAlchemy(model_class=Base)
db.init_app(app)


# CONFIGURE TABLES
class BlogPost(db.Model):
	__tablename__ = "blog_posts"
	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
	subtitle: Mapped[str] = mapped_column(String(250), nullable=False)
	date: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.now)
	body: Mapped[str] = mapped_column(Text, nullable=False)
	
	# Keeps your existing 'author' column storing the integer user ID
	author: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
	# Points to User.posts
	author_details = relationship("User", back_populates="posts")

	img_url: Mapped[str] = mapped_column(String(250), nullable=False)

	#***************Parent Relationship*************#
	comments = relationship("Comment", back_populates="parent_post", order_by="desc(Comment.date)")


# TODO: Create a User table for all your registered users.
# Add UserMixin to your User model class definition (class User(UserMixin, db.Model):)
# so Flask-Login automatically provides is_active, is_authenticated, is_anonymous, and get_id().
class User(UserMixin, db.Model):
	__tablename__ = "users"
	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	name: Mapped[str] = mapped_column(String(250), nullable=True)
	email: Mapped[str] = mapped_column(String(250), nullable=True)
	password: Mapped[str] = mapped_column(String(250), nullable=True)

	# Points to BlogPost.author_details
	posts = relationship("BlogPost", back_populates="author_details")

	# *******Add parent relationship*******#
	# "comment_author" refers to the comment_author property in the Comment class.
	comments = relationship("Comment", back_populates="comment_author")


# TODO: Create a Comment table for all your comments.
class Comment(db.Model):
	__tablename__ = "comments"
	id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
	text: Mapped[str] = mapped_column(Text, nullable=False)

	# *******Add child relationship*******#
	# "users.id" The users refers to the tablename of the User class.
	# "comments" refers to the comments property in the User class.
	author_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
	comment_author = relationship("User", back_populates="comments")

	# ***************Child Relationship*************#
	post_id: Mapped[int] = mapped_column(Integer, ForeignKey("blog_posts.id"), nullable=False)
	parent_post = relationship("BlogPost", back_populates="comments")

	date: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.now)


with app.app_context():
	db.create_all()



# USER SECTION

# TODO: Use Werkzeug to hash the user's password when creating a new user.
@app.route('/register', methods=['GET', 'POST'])
def register():
	registration_form = RegistrationForm()

	if registration_form.validate_on_submit():
		email = registration_form.email.data

		result = db.session.execute(
			db.select(User).where(User.email == email)
		)
		user = result.scalar()

		if user:
			# User already exists
			flash("You've already signed up with that email, log in instead!", "danger")
			return redirect(url_for('login'))

		# this is else part
		hashed_password = generate_password_hash(
			registration_form.password.data,
			method='pbkdf2:sha256',
			salt_length=8
		)
		new_user = User(
			name=registration_form.name.data,
			email=email,
			password=hashed_password
		)
		db.session.add(new_user)
		db.session.commit()

		# flash("Registration successful! Please log in.", "success")
		# return redirect(url_for("login"))

		# This line will authenticate the user with Flask-Login
		login_user(new_user)
		return redirect(url_for("get_all_posts"))

	return render_template("register.html", form=registration_form)


# TODO: Retrieve a user from the database based on their email.
@app.route('/login', methods=['GET', 'POST'])
def login():
	login_form = LoginForm()

	if login_form.validate_on_submit():
		email = login_form.email.data
		password = login_form.password.data

		result = db.session.execute(
			db.select(User).where(User.email == email)
		)
		user = result.scalar()

		# Check stored password hash against entered password hashed.
		if not user:
			flash("This email is not registered with us!!!", "danger")
			return redirect(url_for('login'))

		elif not check_password_hash(user.password, password):
			flash('Password incorrect, please try again.', "danger")
			return redirect(url_for('login'))

		else:
			login_user(user)

			# flash("Successfully logged in", "Success")
			return redirect(url_for('get_all_posts'))

	return render_template("login.html", form=login_form)


@app.route('/logout')
@login_required
def logout():
	logout_user()
	return redirect(url_for('get_all_posts'))


# POST SECTION

# Create admin-only decorator
def admin_only(f):
	@wraps(f)
	def decorated_functions(*args, **kwargs):
		# Prevent AttributeError when a logged-out visitor accesses the route
		if not current_user.is_authenticated:
			flash("Please log in to access this page.", "danger")
			return redirect(url_for("login"))

		# If id is not 1 then return abort with 403 error
		if current_user.id != 1:
			return abort(403)

		# Otherwise continue with the route function
		return f(*args, **kwargs)
	return decorated_functions


@app.route('/')
def get_all_posts():
	page = request.args.get('page', 1, type=int)
	per_page = 5

	pagination = db.paginate(
		db.select(BlogPost).order_by(BlogPost.date.desc()),
		page=page,
		per_page=per_page,
		error_out=False
	)
	return render_template("index.html", all_posts=pagination.items, pagination=pagination)


# TODO: Allow logged-in users to comment on posts
@app.route("/post/<int:post_id>", methods=['GET', 'POST'])
def show_post(post_id):
	requested_post = db.get_or_404(BlogPost, post_id)

	# Add the CommentForm to the route
	comment_form = CommentForm()

	if comment_form.validate_on_submit():
		if not current_user.is_authenticated:
			flash("You need to login or register to comment.", "danger")
			return redirect(url_for("login"))

		new_comment = Comment(
			text=comment_form.text.data,
			author_id=current_user.id,
			post_id=post_id
		)
		db.session.add(new_comment)
		db.session.commit()

		flash("Comment posted!", "success")
		# Redirect forces a clean GET request so page refresh won't re-submit!
		return redirect(url_for("show_post", post_id=post_id))

	return render_template("post.html", post=requested_post, form=comment_form, current_user=current_user)


# TODO: Use a decorator so only an admin user can create a new post
@app.route("/new-post", methods=["GET", "POST"])
@admin_only
def add_new_post():
	if not current_user.is_authenticated:
		return redirect(url_for("login"))

	post_form = CreatePostForm()

	if post_form.validate_on_submit():
		new_post = BlogPost(
			title=post_form.title.data,
			subtitle=post_form.subtitle.data,
			body=post_form.body.data,
			img_url=post_form.img_url.data,
			author=current_user.id,
			date=post_form.date.data
		)
		db.session.add(new_post)
		db.session.commit()

		flash("Post created successfully!", "success")
		return redirect(url_for("get_all_posts"))

	return render_template("make-post.html", form=post_form)


# TODO: Use a decorator so only an admin user can edit a post
@app.route("/edit-post/<int:post_id>", methods=["GET", "POST"])
@admin_only
def edit_post(post_id):
	post = db.get_or_404(BlogPost, post_id)
	edit_post_form = CreatePostForm(obj=post)

	if edit_post_form.validate_on_submit():
		post.title = edit_post_form.title.data
		post.subtitle = edit_post_form.subtitle.data
		post.img_url = edit_post_form.img_url.data
		post.author = current_user.id
		post.body = edit_post_form.body.data

		db.session.commit()

		flash("Post updated successfully!", "success")
		return redirect(url_for("show_post", post_id=post.id))

	return render_template("make-post.html", form=edit_post_form, post=post, is_edit=True)


# TODO: Use a decorator so only an admin user can delete a post
@app.route("/delete/<int:post_id>")
@admin_only
def delete_post(post_id):
	post_to_delete = db.get_or_404(BlogPost, post_id)
	db.session.delete(post_to_delete)
	db.session.commit()
	return redirect(url_for('get_all_posts'))



@app.route("/about")
def about():
	return render_template("about.html")


@app.route("/contact")
def contact():
	return render_template("contact.html")

# ERROR MODES

#  401 - Unauthorised page
@login_manager.unauthorized_handler
def unauthorized():
	return render_template("401.html"), 401


# 403 - Forbidden Error Handler
@app.errorhandler(403)
def forbidden(error):
	return render_template("403.html"), 403


# 404 - Page not found
@app.errorhandler(404)
def page_not_found(error):
	return render_template("404.html"), 404


@app.template_filter('gravatar')
def gravatar_url(email, size=100, default='retro', rating='g'):
	email_str = (email or "").strip().lower()
	email_hash = hashlib.md5(email_str.encode('utf-8')).hexdigest()
	return f"https://gravatar.com{email_hash}?s={size}&d={default}&r={rating}"



if __name__ == "__main__":
	app.run(debug=False, port=5002)
