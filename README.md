# GameRank — Web Application (Django)

## Overview
GameRank is a web platform that allows users to discover, rate and comment on video games.  
The application implements a complete client-server architecture including authentication, user interaction and data persistence.

The goal of the project was to understand backend service development, database interaction and HTTP-based application behaviour.

---

## Features
- User registration and authentication
- Game catalogue browsing
- Rating and commenting system
- Followed games and user profiles
- Dynamic content rendering
- REST data consumption

---

## Architecture
Backend developed using Django framework.

The system follows a typical web service structure:
Client (browser) → HTTP → Django server → Database

---

## Technologies
- Python
- Django
- SQLite
- HTML/CSS
- HTTP / client-server architecture

---

## How to run
```bash
### 1. Clone repository
git clone https://github.com/gonzaloop1494/gamerank-django.git
cd gamerank-django 
### 2. Install dependencies
pip install -r requirements.txt
### 3. Run migrations
python manage.py migrate
### 4. Start server
python manage.py runserver
### 5. Open browser
http://127.0.0.1:8000/
