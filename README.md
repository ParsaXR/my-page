# My Personal Blog
<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
</p>
<p align="center">
  <a href="https://my-page-k0iq.onrender.com/">Live Demo</a> |
  <a href="https://github.com/ParsaXR/my-page">GitHub Repository</a>
</p>
A personal blogging platform built with **Python and Django**, featuring content management, user authentication, comments, and cloud-based media storage.

## Live Demo

[**Visit My Personal Blog**](https://my-page-k0iq.onrender.com/)

> **Note:** The application is hosted on Render's free tier. The server may go into an idle state after a period of inactivity. As a result, the first visit may take a little longer while the server starts up. Subsequent visits should be faster.

## Overview

My Personal Blog is a full-stack web application developed to gain practical experience in backend development and understand the process of building and deploying a production-ready Django application.

The project includes a blog management system, database integration, media handling, and production deployment.

## Features

- **Blog Management:** Create, edit, and manage blog posts.
- **Authentication:** User authentication and admin dashboard.
- **Categories & Tags:** Organize blog content.
- **Comment System:** Allow users to interact with blog posts.
- **Media Management:** Upload and manage images.
- **Database Integration:** PostgreSQL for production data storage.
- **Cloud Storage:** Cloudinary integration for media files.
- **Production Deployment:** Deployed using Render.
- **Static Files Management:** Static asset collection and serving.

## Tech Stack

| Technology   | Purpose             |
| ------------ | ------------------- |
| Python       | Backend programming |
| Django       | Web framework       |
| PostgreSQL   | Database            |
| HTML & CSS   | Frontend            |
| Cloudinary   | Media storage       |
| Gunicorn     | WSGI server         |
| WhiteNoise   | Static file serving |
| Git & GitHub | Version control     |
| Render       | Deployment          |

## Why Render?

I chose Render to deploy the application and use a PostgreSQL database in a production environment.

This allowed me to move beyond local SQLite development and gain practical experience working with a production database and cloud hosting infrastructure.

## Deployment

The application is deployed on **Render** with PostgreSQL as the production database and Cloudinary for media storage.

The `build.sh` script handles:

- Installing project dependencies
- Collecting static files
- Applying database migrations

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/ParsaXR/my-page.git
cd my-page
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure your database and Cloudinary credentials.

Never commit your `.env` file.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an admin account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building backend applications with Django.
- Designing and working with relational databases.
- Implementing authentication and content management.
- Handling static and media files.
- Managing environment variables and sensitive credentials.
- Deploying Django applications to production.
- Using Git and GitHub for version control.

## Author

**Parsa**

Computer Engineering Student | Aspiring Backend Developer

[GitHub Profile](https://github.com/ParsaXR)

---

*This project is part of my journey toward becoming a professional backend developer.*
