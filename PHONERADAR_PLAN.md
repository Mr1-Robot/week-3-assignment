# Phone Radar Website Plan

## Sitemap

- `/index` - Main landing page with introduction to Phone Radar.
- `/reviews/` - Public page that lists available phone reviews.
- `/accounts/login/` - Member login page using Django authentication.
- `/accounts/logout/` - Member logout page using Django authentication.
- `/reviews/member-area/` - Protected area for logged-in members.
- `/admin/` - Admin interface for managing brands, phone models, reviews, and resources.

## Storyboard

1. A visitor opens `/index` and sees the main page for the Phone Radar website.
2. The visitor opens `/reviews/` to browse the list of published phone reviews.
3. A new user registers as a member through the planned registration feature, then logs in through `/accounts/login/`.
4. After logging in, the member opens `/reviews/member-area/` and proceeds to the admin site to add a new phone brand, phone model, review, or related resource link.
5. Other visitors can return to `/reviews/` to see the updated review list.

## Requirement Mapping

- List of available phone reviews: handled by `/reviews/`.
- Member login before adding content: handled by Django authentication and the protected member area.
- New phone and review resources: supported by the `Brand`, `PhoneModel`, `Review`, and `ReviewResource` models.
