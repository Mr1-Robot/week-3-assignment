# Phone Radar

Phone Radar is a Django web application for tracking phone brands, phone models, and public review content. It combines the Week 3 assignment requirements into a single project and extends them with a template-based frontend, member signup and login, product-level review submission, and product image gallery uploads.

## Features

- Public landing page at `/index`
- Public review feed
- Brand listing page
- Phone listing page
- Phone detail page with review history
- Member signup and login
- Logged-in-only review submission form on each phone page
- Admin management for brands, phones, reviews, resources, games, and phone gallery images
- Product image gallery uploads using Django media files

## Project Structure

- `main`:
  Main frontend pages and signup flow
- `PhoneReview`:
  Brand, phone, review, review resource, and phone image models plus frontend views
- `games`:
  Part A assignment app with the `Game` model
- `templates/`:
  Shared Django templates
- `static/`:
  Shared frontend CSS
- `media/`:
  Uploaded phone gallery images during development

## Requirements

- Python 3.12+
- Django installed in the local virtual environment
- Pillow installed for image uploads

## How To Run

From the project folder:

```bash
cd "/Users/muammar.jsx/Documents/University Malaya (UM)/semester-2/WOC7014 - FRAMEWORK BASED SOFTWARE DESIGN AND DEVELOPMENT/week-3/week-3-assingment"
source venv/bin/activate
python manage.py migrate
python manage.py runserver
```

Then open:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/index`
- `http://127.0.0.1:8000/reviews/`
- `http://127.0.0.1:8000/reviews/brands/`
- `http://127.0.0.1:8000/reviews/phones/`
- `http://127.0.0.1:8000/admin/`

## Default Admin Account

The local development database already has a superuser:

- Username: `admin`
- Password: `Admin12345!`

## User Flow

1. Visitors can browse the home page, brands, phones, and reviews.
2. Users can create an account at `/accounts/signup/`.
3. Logged-in users can access the member area.
4. Logged-in users can submit reviews from each phone detail page.
5. Admin users can manage all data and upload gallery images through the Django admin site.

## Uploading Product Images

1. Log in to the admin site.
2. Open a phone model entry.
3. Add one or more `Phone Images`.
4. Upload image files directly from your computer.
5. Mark one image as primary if you want it to be used on phone listing cards.

## Running Tests

```bash
source venv/bin/activate
python manage.py test
python manage.py check
```
