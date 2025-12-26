# Yami Food Restaurant

A comprehensive Django-based restaurant management system featuring menu display, table reservations, blog functionality, and customer contact management.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Architecture](#project-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Database Models](#database-models)
- [URL Routing](#url-routing)
- [Contributing](#contributing)

## 🌟 Overview

Yami Food Restaurant is a full-featured web application designed for restaurant businesses. It provides a complete digital presence with menu management, online table reservations, a blog system for sharing culinary content, and customer communication tools.

## ✨ Features

### 🍽️ Food & Menu Management
- Display all food items with categorization (drinks, lunch, dinner)
- Individual food detail pages with images, descriptions, ratings, and prices
- Gallery showcase for restaurant ambiance and dishes
- Food type filtering and organization

### 📅 Reservation System
- Online table booking with date and time selection
- Guest count validation (1-7 people)
- Email and phone number validation
- Automatic phone number normalization to Iranian format (+98)

### 📝 Blog (Weblog) System
- Create and publish blog posts
- Category and tag-based organization
- Pagination support (3 posts per page)
- Comment system for blog engagement
- Search functionality across titles and content
- Recent posts sidebar
- Filter by category or tag

### 📧 Contact Management
- Contact form for customer inquiries
- Email validation
- Automatic timestamp recording
- Guest count tracking for special requests

## 🛠️ Technology Stack

- **Framework:** Django 5.2.5
- **Language:** Python 3.12
- **Database:** SQLite3
- **Template Engine:** Django Templates
- **Static Files:** CSS, JavaScript, Images
- **Authentication:** Django Auth System

## 🏗️ Project Architecture

The project follows Django's MVT (Model-View-Template) architecture pattern with modular app design:

```
Yami-food-restaurant/
│
├── config/                 # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL routing
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
│
├── foods/                  # Food & Menu App
│   ├── models.py          # Foods, Gallery models
│   ├── views.py           # Home, menu, detail views
│   ├── urls.py            # Food-related routes
│   └── admin.py           # Admin interface
│
├── reservation/            # Table Reservation App
│   ├── models.py          # Reservation model
│   ├── views.py           # Booking view
│   ├── forms.py           # Reservation form
│   └── urls.py            # Reservation routes
│
├── weblog/                 # Blog System App
│   ├── models.py          # Weblog, Category, Tag, Comment
│   ├── views.py           # Blog list, detail, search views
│   ├── forms.py           # Comment form
│   └── urls.py            # Blog routes
│
├── contact/                # Contact Management App
│   ├── models.py          # Contact model
│   ├── views.py           # Contact form view
│   ├── forms.py           # Contact form
│   └── urls.py            # Contact routes
│
├── templates/              # HTML Templates
│   ├── base.html          # Base template
│   ├── foods/             # Food templates
│   ├── weblogs/           # Blog templates
│   └── template_parts/    # Reusable components
│
├── static/                 # Static Assets
│   ├── css/               # Stylesheets
│   ├── js/                # JavaScript files
│   ├── fonts/             # Web fonts
│   └── images/            # Static images
│
├── media/                  # User-uploaded files
│   ├── foods/             # Food images
│   ├── gallery/           # Gallery images
│   └── weblog/            # Blog images
│
├── manage.py               # Django management script
└── db.sqlite3              # Database file
```

## 📦 Installation

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Yami-food-restaurant
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv env
   # Windows
   env\Scripts\activate
   # Linux/Mac
   source env/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django
   pip install Pillow  # For image handling
   pip install sqlparse  # For SQL formatting
   ```

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files:**
   ```bash
   python manage.py collectstatic
   ```

7. **Run development server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the application:**
   - Frontend: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## 🎯 Usage

### Admin Panel

1. Login to `/admin/` with superuser credentials
2. Manage content:
   - **Foods:** Add/edit menu items with images, prices, and ratings
   - **Gallery:** Upload restaurant and food images
   - **Weblogs:** Create blog posts with categories and tags
   - **Reservations:** View customer bookings
   - **Contacts:** Review customer inquiries

### User Interface

- **Home Page (/):** Browse featured foods and gallery
- **Menu (/menu/):** View complete food catalog
- **About (/about/):** Restaurant information
- **Gallery (/gallery/):** Photo gallery
- **Reservations (/book/):** Book a table online
- **Blog (/blog/):** Read blog posts, filter by category/tag
- **Contact (/contact/):** Send inquiries

## 📂 Project Structure

### Core Configuration (`config/`)

#### `settings.py`
Main Django configuration file containing:
- **SECRET_KEY:** Django secret key for cryptographic signing
- **DEBUG:** Development mode flag
- **INSTALLED_APPS:** Registered Django apps (foods, reservation, contact, weblog)
- **MIDDLEWARE:** Security and session management
- **DATABASES:** SQLite database configuration
- **STATIC_URL & MEDIA_URL:** Asset serving configuration
- **TEMPLATES:** Template engine configuration
- **LANGUAGE_CODE:** Internationalization settings (en-us)
- **TIME_ZONE:** UTC timezone setting

#### `urls.py`
Main URL dispatcher:
- `/admin/` → Django admin interface
- `/` → Foods app (home, menu, gallery)
- `/book/` → Reservation system
- `/contact/` → Contact form
- `/blog/` → Blog system
- Static and media file serving configuration

#### `wsgi.py`
WSGI (Web Server Gateway Interface) entry point for deployment with WSGI-compatible servers like Gunicorn or uWSGI.

#### `asgi.py`
ASGI (Asynchronous Server Gateway Interface) entry point for asynchronous deployments.

### Foods App (`foods/`)

#### `models.py`
**Foods Model:**
- `name`: Food item name (max 15 chars)
- `description`: Brief description (max 50 chars)
- `rate`: Rating score (integer, default 0)
- `price`: Decimal price (max 4 digits, 2 decimal places)
- `published_date`: Auto-generated timestamp
- `photo`: Image upload to `media/foods/`
- `type`: Category choice (drinks, lunch, dinner)

**Gallery Model:**
- `photo`: Image upload to `media/gallery/`

#### `views.py`
- `home(request)`: Landing page with all foods and gallery
- `food_detail(request, id)`: Individual food item details
- `menu(request)`: Complete menu display
- `about(request)`: Restaurant about page
- `gallery(request)`: Photo gallery view

#### `urls.py`
URL patterns for food-related pages

#### `admin.py`
Admin interface registration for Foods and Gallery models

### Reservation App (`reservation/`)

#### `models.py`
**Reservation Model:**
- `name`: Customer name (max 100 chars)
- `email`: Email with validation
- `phone`: Iranian phone number with regex validation
- `number`: Party size (1-7 people with validators)
- `date`: Reservation date
- `time`: Reservation time
- `save()`: Custom save method for phone normalization

**Phone Normalization Logic:**
- Converts `09xxxxxxxxx` to `+989xxxxxxxxx`
- Converts `9xxxxxxxxx` to `+989xxxxxxxxx`
- Ensures consistent international format

#### `views.py`
- `reserve(request)`: Handle reservation form submission (GET/POST)

#### `forms.py`
Django ModelForm for Reservation with automatic validation

### Weblog App (`weblog/`)

#### `models.py`

**Weblog Model:**
- `title`: Post title (max 50 chars)
- `summary`: Brief summary (max 200 chars)
- `content`: Full post content (TextField)
- `author`: ForeignKey to Django User model
- `published_date`: Auto-timestamp
- `image`: Featured image upload to `media/weblog/`
- `category`: ForeignKey to Category
- `tags`: ManyToMany relationship with Tag

**Category Model:**
- `title`: Category name (max 20 chars)
- `slug`: URL-friendly identifier

**Tag Model:**
- `title`: Tag name (max 10 chars)
- `slug`: URL-friendly identifier

**Comment Model:**
- `name`: Commenter name (max 50 chars)
- `email`: Commenter email
- `message`: Comment content (TextField)
- `date`: Auto-timestamp
- `weblog`: ForeignKey to Weblog

#### `views.py`
- `blog_list(request)`: Paginated blog list (3 per page)
- `blog_detail(request, id)`: Individual post with comments
- `blog_tag(request, tag)`: Filter posts by tag
- `blog_category(request, category)`: Filter posts by category
- `search(request)`: Search posts by title or content (Q objects)

#### `forms.py`
Django ModelForm for Comment submission

### Contact App (`contact/`)

#### `models.py`
**Contact Model:**
- `name`: Sender name (max 50 chars)
- `email`: Sender email with validation
- `number`: Guest count for inquiry (1-5 with validators)
- `message`: Inquiry message (TextField)
- `time`: Auto-timestamp

#### `views.py`
- `contact(request)`: Handle contact form (GET/POST)

#### `forms.py`
Django ModelForm for Contact with validation

### Templates (`templates/`)

**Base Template:**
- `base.html`: Master template with common header, footer, navigation

**Page Templates:**
- `about.html`: About page
- `contact.html`: Contact form page
- `gallery.html`: Photo gallery
- `menu.html`: Full menu display
- `reservation.html`: Booking form

**App-Specific Templates:**
- `foods/home.html`: Homepage
- `foods/detail.html`: Food detail page
- `weblogs/blog.html`: Blog list page
- `weblogs/blog-details.html`: Individual blog post

**Reusable Components (`template_parts/`):**
- Header, footer, navigation, sidebar components

### Static Files (`static/`)

#### `css/`
Stylesheets for layout, typography, and responsive design

#### `js/`
JavaScript files for interactivity and dynamic features

#### `fonts/`
Web fonts for typography

#### `images/`
Static images (logos, backgrounds, icons)

### Media Files (`media/`)

User-uploaded content organized by app:
- `foods/`: Food item images
- `gallery/`: Restaurant gallery photos
- `weblog/`: Blog post featured images

## 🗄️ Database Models

### Entity Relationship Overview

```
User (Django Auth)
  ↓ (1:N)
Weblog
  ↓ (1:N)         ↓ (N:1)        ↓ (N:N)
Comment        Category          Tag

Foods (Independent)

Gallery (Independent)

Reservation (Independent)

Contact (Independent)
```

### Model Details

| **Model** | **Key Fields** | **Relationships** | **Validators** |
|-----------|---------------|-------------------|----------------|
| **Foods** | name, description, price, rate, type, photo | None | Price decimal validation |
| **Gallery** | photo | None | - |
| **Reservation** | name, email, phone, date, time, number | None | Phone regex, Email, Min/Max validators |
| **Contact** | name, email, number, message | None | Email, Min/Max validators |
| **Weblog** | title, summary, content, image | author (User), category (Category), tags (Tag) | - |
| **Category** | title, slug | weblogs (reverse) | - |
| **Tag** | title, slug | weblogs (reverse) | - |
| **Comment** | name, email, message | weblog (Weblog) | - |

## 🔗 URL Routing

### Main URLs (`config/urls.py`)

| **URL Pattern** | **App** | **Description** |
|----------------|---------|-----------------|
| `/admin/` | Django Admin | Admin interface |
| `/` | foods | Home and menu pages |
| `/book/` | reservation | Reservation system |
| `/contact/` | contact | Contact form |
| `/blog/` | weblog | Blog system |

### Foods URLs (`foods/urls.py`)

| **URL** | **View** | **Name** | **Description** |
|---------|----------|----------|-----------------|
| `/` | home | home | Homepage |
| `/menu/` | menu | menu | Full menu |
| `/about/` | about | about | About page |
| `/gallery/` | gallery | gallery | Photo gallery |
| `/food/<id>/` | food_detail | food_detail | Food details |

### Reservation URLs (`reservation/urls.py`)

| **URL** | **View** | **Name** | **Description** |
|---------|----------|----------|-----------------|
| `/book/` | reserve | reserve | Table booking |

### Weblog URLs (`weblog/urls.py`)

| **URL** | **View** | **Name** | **Description** |
|---------|----------|----------|-----------------|
| `/blog/` | blog_list | blog_list | All posts (paginated) |
| `/blog/<id>/` | blog_detail | blog_detail | Single post with comments |
| `/blog/tag/<tag>/` | blog_tag | blog_tag | Posts by tag |
| `/blog/category/<category>/` | blog_category | blog_category | Posts by category |
| `/blog/search/` | search | search | Search posts |

### Contact URLs (`contact/urls.py`)

| **URL** | **View** | **Name** | **Description** |
|---------|----------|----------|-----------------|
| `/contact/` | contact | contact | Contact form |

## 🔧 Key Features Implementation

### Pagination
- Implemented in `weblog/views.py`
- Uses Django's `Paginator` class
- 3 blog posts per page

### Search Functionality
- Implemented using Django's `Q` objects
- Searches both title and content fields
- Case-insensitive matching (`icontains`)

### Form Validation
- Phone number regex: `^(?:\+98|0)?9\d{9}$`
- Email validation using Django's `EmailValidator`
- Min/Max validators for guest counts

### Image Handling
- Uses Pillow library
- Organized upload directories by app
- Default images provided

### Phone Number Normalization
- Custom `save()` method in Reservation model
- Converts all Iranian numbers to international format
- Handles various input formats

## 🚀 Deployment Considerations

### Production Checklist

1. **Security:**
   - Set `DEBUG = False` in production
   - Change `SECRET_KEY` to secure random value
   - Update `ALLOWED_HOSTS` with your domain
   - Use environment variables for sensitive data

2. **Database:**
   - Migrate from SQLite to PostgreSQL/MySQL for production
   - Update `DATABASES` configuration in settings.py

3. **Static Files:**
   - Configure static file serving with WhiteNoise or CDN
   - Run `python manage.py collectstatic`

4. **Media Files:**
   - Use cloud storage (AWS S3, Google Cloud Storage)
   - Install django-storages

5. **Web Server:**
   - Use Gunicorn or uWSGI with Nginx
   - Configure proper WSGI settings

6. **HTTPS:**
   - Obtain SSL certificate
   - Configure `SECURE_SSL_REDIRECT = True`

## 📝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit changes (`git commit -m 'Add YourFeature'`)
4. Push to branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Author

Developed as a comprehensive restaurant management system using Django framework.

---

**Note:** This is a development version. Ensure proper security configurations before deploying to production.
