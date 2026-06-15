# Connectly — Social Media Platform

Connectly is a Django-based social media platform built as part of the CodeAlpha Full Stack Development Internship.

It is designed as a real, extensible social platform where users can create profiles, publish posts, follow people, like posts, comment on discussions, and receive notifications.

## Features

* User registration, login, and logout
* Custom user model
* Public user profiles
* Edit profile with bio, location, website, and avatar
* Create, edit, and delete posts
* Upload images with posts
* Like and unlike posts
* Dedicated post discussion page
* Add and delete comments
* Follow and unfollow users
* Discover/search users
* Personalized following feed
* Notification system for follows, likes, and comments
* Mark notifications as read
* Django admin panel for managing users, posts, comments, likes, follows, and notifications
* Responsive and polished custom UI

## Tech Stack

* Python
* Django
* SQLite
* HTML
* CSS
* Bootstrap
* Django Templates

## Project Structure

```text
CodeAlpha_SocialMediaPlatform/
├── accounts/
├── core/
├── posts/
├── relationships/
├── connectly/
├── templates/
├── static/
├── screenshots/
├── manage.py
├── requirements.txt
└── README.md
```

## Screenshots

### Feed

![Feed](screenshots/01-feed.png)

### Post Discussion

![Post Discussion](screenshots/02-discussion.png)

### Profile

![Profile](screenshots/03-profile.png)

### Discover People

![Discover People](screenshots/04-discover.png)

### Notifications

![Notifications](screenshots/05-notifications.png)

## Setup Instructions

Clone the repository:

```bash
git clone https://github.com/nandithasd545/CodeAlpha_SocialMediaPlatform.git
cd CodeAlpha_SocialMediaPlatform
```

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Create a superuser:

```bash
python manage.py createsuperuser
```

Run the development server:

```bash
python manage.py runserver
```

Open the app:

```text
http://127.0.0.1:8000/
```

## Main Modules

### Accounts

Handles user registration, login, logout, profile creation, profile editing, and user discovery.

### Posts

Handles post creation, post editing, post deletion, likes, comments, and post discussion pages.

### Relationships

Handles follow and unfollow functionality.

### Core

Handles homepage feed, following feed, notifications, and shared platform pages.

## Internship Task

This project was created for the CodeAlpha Full Stack Development Internship.

Task: Social Media Platform

## Author

Nanditha S D
