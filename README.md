# 🔐 Flask Blog — Full-Stack Blog with Authentication

A full-stack blog web application built with **Python**, **Flask**, **SQLAlchemy 2.0**, and **MySQL** that allows users to register, log in, read articles, and leave comments. An authenticated administrator can create, edit, paginate, and delete rich-text blog posts through a responsive Bootstrap 5 interface.

The goal of this project is to demonstrate secure Flask authentication, role-based route protection, relational database design, rich-text content publishing, and polished full-stack user experience.

---

## 🚀 Technologies Used

- **Backend:** Python 3, Flask, SQLAlchemy 2.0 (`Flask-SQLAlchemy`)
- **Database:** MySQL (`PyMySQL`, `cryptography`)
- **Frontend:** HTML5, CSS3, Bootstrap 5 (`Bootstrap-Flask`), Jinja2
- **Authentication:** `Flask-Login`, Werkzeug Password Hashing
- **Rich-Text Editor:** `Flask-CKEditor`
- **Forms & Validation:** `Flask-WTF`, WTForms, `email-validator`
- **UI/UX Enhancements:** SweetAlert2, Full-Screen Loading Overlay, Toast Notifications, Server-Side Pagination
- **Configuration & Version Control:** `python-dotenv`, Git & GitHub

---

## 📌 Project Architecture

```text
Browser (Bootstrap 5 + CKEditor + SweetAlert2 + Loader UI)
      │
      ▼  HTTP Requests (GET / POST)
Flask Application (main.py + Flask-WTF Validation)
Render Web Service (Gunicorn + Flask Application) --> For Production
      │
      ▼  SQLAlchemy 2.0 ORM + PyMySQL Driver
MySQL Database (users, blog_posts, and comments tables)
TiDB Cloud MySQL-Compatible Database --> For Production
      │
      └── users, blog_posts, and comments tables
```

---

## ✨ Key Functionality

- **User Authentication:**
  - **Register (`/register`):** Creates a user account with a securely hashed PBKDF2-SHA256 password.
  - **Login (`/login`):** Retrieves the registered user and validates the password with Werkzeug.
  - **Logout (`/logout`):** Clears the authenticated Flask-Login session.
- **Blog Management:**
  - **Read All (`/`):** Orders posts by publication date (`DESC`) and renders five posts per page using `db.paginate()`.
  - **Read Single (`/post/<int:post_id>`):** Displays the full article, cover image, author details, and comments.
  - **Create (`/new-post`):** Uses the Flask-CKEditor rich-text editor to publish a new article. This route is restricted to the administrator.
  - **Update (`/edit-post/<int:post_id>`):** Pre-populates the post form and updates the selected article.
  - **Delete (`/delete/<int:post_id>`):** Removes a blog post after SweetAlert2 confirmation.
- **Comments:**
  - Authenticated users can submit comments below individual posts.
  - Comments are linked to both the registered user and the parent blog post.
- **Interactive UI & UX:**
  - **SweetAlert2 Confirmation Modal:** Confirms post deletion before database removal.
  - **Full-Screen Loading Overlay:** Provides feedback during form submission and deletion.
  - **Flash & Toast Notifications:** Displays login, registration, validation, and success feedback.
  - **Server-Side Pagination:** Efficiently navigates between newer and older posts.
- **Custom Error Pages:**
  - Unauthorized access, forbidden administrator routes, and missing pages return custom 401, 403, and 404 views.

---

## 📂 Project Structure

```text
python-flask-blog-with-auth/
├── static/
│   ├── assets/
│   │   ├── favicon.ico
│   │   └── img/             # Blog, profile, and page header images
│   ├── css/
│   │   ├── styles.css       # Clean Blog Bootstrap theme
│   │   └── custom.css       # Loader and toast notification styling
│   └── js/
│       ├── scripts.js       # Theme navigation and scroll behavior
│       └── custom.js        # Loader, toast, and delete confirmation logic
├── templates/
│   ├── partials/
│   │   └── ui_overlays.html # Loading and toast overlays
│   ├── header.html          # Navigation, metadata, and Bootstrap assets
│   ├── footer.html          # Footer and shared JavaScript assets
│   ├── index.html           # Paginated blog feed
│   ├── post.html            # Full post and comment view
│   ├── make-post.html       # Create and edit post form
│   ├── register.html        # Registration form
│   ├── login.html           # Login form
│   ├── about.html           # About page
│   ├── contact.html         # Contact page
│   ├── 401.html             # Unauthorized response
│   ├── 403.html             # Forbidden response
│   └── 404.html             # Not-found response
├── screenshots/
│   ├── authentication.png   # Registration and login screens
│   ├── comments.png         # Authenticated comment view
│   ├── delete-alert.png     # Delete confirmation dialog
│   ├── editor.png           # Create and edit post interface
│   └── home.png             # Paginated home page
├── .env                     # Database and Flask secret credentials
├── .gitignore               # Excludes .env, virtual environments, and caches
├── forms.py                 # Registration, login, post, and comment forms
├── main.py                  # Flask routes, SQLAlchemy models, and configuration
├── Procfile                 # Gunicorn start command for cloud hosting
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

---

## 🗄️ Database Models

### User

- Stores the user's name, email, and hashed password
- Maintains a one-to-many relationship with blog posts
- Maintains a one-to-many relationship with comments

### BlogPost

- Stores the title, subtitle, publication date, rich-text body, and image URL
- Links to the `User` model through the author ID
- Has one-to-many relationships with comments

### Comment

- Stores rich-text comment content and publication date
- Links to the registered comment author
- Links to the parent blog post

SQLAlchemy creates the required tables automatically when the application starts.

---

## ⚙️ Prerequisites

Before running this project locally, ensure you have installed:

1. **Python 3.10+**
2. **MySQL Server** (MySQL Workbench, XAMPP, or WAMP)
3. **Git**

Verify Python installation:

```bash
python --version
```

---

## 🛠️ Local Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sanjay-karmakar/python-flask-blog-with-auth.git
cd python-flask-blog-with-auth
```

### 2. Create & Activate a Virtual Environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Required Packages

```bash
# Windows
python -m pip install -r requirements.txt

# macOS / Linux
pip3 install -r requirements.txt
```

Core packages include `Flask`, `Flask-SQLAlchemy`, `PyMySQL`, `cryptography`, `Flask-WTF`, `WTForms`, `email-validator`, `Bootstrap-Flask`, `Flask-CKEditor`, `Flask-Login`, `bleach`, `gunicorn`, and `python-dotenv`.

Gunicorn is the production-ready web server used to run the Flask application for real users. The `Procfile` is a simple configuration file tells cloud hosting platforms (like Render, Railway, or Heroku) to start the app with `gunicorn main:app`.

### 4. Create the MySQL Database

Open MySQL Workbench, phpMyAdmin, or the MySQL CLI and create an empty database:

```sql
CREATE DATABASE python_blog_db;
```

SQLAlchemy will automatically generate the `users`, `blog_posts`, and `comments` tables on startup.

### 5. Configure Environment Variables

Create a `.env` file in the project root and add the Flask secret key and MySQL credentials:

```env
SECRET_KEY=your_long_random_flask_secret_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=python_blog_db
```

**Security:** Never upload your `.env` file or database passwords to GitHub.

### 6. Run the Application

```bash
python main.py
```

Open your browser and navigate to **`http://127.0.0.1:5002`**.

---

## 🌐 Production

The production application is hosted on **Render**, and its MySQL-compatible database is hosted on **TiDB Cloud**.

- **Cloud Hosting Platform:** Render
- **Production Database:** TiDB Cloud
- **Production Server:** Gunicorn

### Render Web Service

1. Push the project to GitHub.
2. Create a new Render web service and connect the repository.
3. Set the build command to:

```bash
pip install -r requirements.txt
```

4. Set the start command to:

```bash
gunicorn main:app
```

Render can also use the repository's `Procfile` for the start command.

### TiDB Cloud Database

Create a TiDB Cloud cluster and add the following environment variables to the Render web service:

```env
SECRET_KEY=your_long_random_flask_secret_key
DB_HOST=your_tidb_host:4000
DB_USER=your_tidb_username
DB_PASSWORD=your_tidb_password
DB_NAME=your_tidb_database_name
```

The `DB_HOST` value should include TiDB Cloud's MySQL port (normally `4000`) in host:port format.

---

## 👤 Administrator Setup

The application currently uses user ID `1` as the administrator account.

1. Start the application and open the registration page.
2. Register the first account.
3. Its database ID should be `1`.
4. Use that account to access the create, edit, and delete controls.

Any route decorated with `@admin_only` also validates that the user is logged in and that the current user ID is `1`.

---

## 📸 Screenshots

![Home Page & Pagination](screenshots/home.png)
![Registration or Login](screenshots/authentication.png)
![Create & Edit Post with CKEditor](screenshots/editor.png)
![Post Comments](screenshots/comments.png)
![SweetAlert2 Delete Confirmation](screenshots/delete-alert.png)

---

## 🔒 `.gitignore`

Ensure the following files and folders are excluded from Git commits:

```text
venv/
.venv/
__pycache__/
*.pyc
.env
.idea/
.vscode/
```

---

## 🧠 What I Learned

Through building this project, I practiced:

- Building Flask routes and handling protected HTTP requests
- Using Flask-Login for registration, login, logout, and authenticated sessions
- Hashing passwords with Werkzeug instead of storing plaintext credentials
- Designing SQLAlchemy relationships between users, posts, and comments
- Integrating Flask-SQLAlchemy with MySQL through PyMySQL
- Implementing server-side pagination with `db.paginate()`
- Building WTForms with Flask-WTF validation and CSRF protection
- Integrating Flask-CKEditor for rich-text content creation
- Creating custom admin-only route protection
- Building polished interactions with Bootstrap 5, SweetAlert2, notifications, and loading overlays

---

## 🔄 Future Improvements

- Replace the fixed user ID with an explicit role and permission system
- Add password reset and email verification
- Add user profile images and biographical details
- Add post categories and search filtering
- Add comment editing and deletion controls
- Improve rich-text HTML sanitization
- Add automated authentication and authorization tests

---

## 👨‍💻 Author

**Sanjay Karmakar**

Full-Stack Python & Flask Developer

- GitHub: [@sanjay-karmakar](https://github.com/sanjay-karmakar)
- LinkedIn: [Connect with me on LinkedIn](https://www.linkedin.com/in/sanjay-karmakar-a05827163)

### 📌 Tagline

*Turning ideas into clean, interactive full-stack web applications.*
