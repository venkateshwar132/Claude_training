# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**SIP Calculator** is a Flask web application for calculating Systematic Investment Plan returns. It features:
- A public calculator page (`/`) where users input monthly investment, annual return rate, and duration
- A year-by-year growth visualization using Chart.js
- A protected admin dashboard (`/admin/dashboard`) with dummy session-based authentication
- Mock statistics and recent calculations displayed on the admin panel

## Architecture

### Backend Structure
- **[app.py](app.py)** — Single Flask application file containing all routes and business logic
  - `calculate_sip()` function implements the SIP formula: `M = P × ({[1 + i]^n – 1} / i) × (1 + i)` where `i = annual_rate / 12 / 100` and `n = months`
  - Returns a dict with `total_invested`, `estimated_returns`, `maturity_value`, and `yearly_breakdown` (list for chart)
  - Routes: `/` (calculator), `/admin`, `/admin/login`, `/admin/dashboard` (protected), `/admin/logout`
  - Session-based auth: stores `session['admin_logged_in']` on successful login with dummy credentials (admin/admin123)

### Frontend Structure
- **[templates/base.html](templates/base.html)** — Base template with Bootstrap 5 CDN, navbar, flash message rendering, and Chart.js CDN script
- **[templates/index.html](templates/index.html)** — Calculator form and results display
  - Renders 3 stat cards (Total Invested, Estimated Returns, Maturity Value)
  - Inline Chart.js script using `result.yearly_breakdown` from Flask context to build a grouped bar chart
  - Jinja2 filters to format numbers and convert Python lists to JSON for JS consumption
- **[templates/admin/login.html](templates/admin/login.html)** — Centered login form with demo credentials display
- **[templates/admin/dashboard.html](templates/admin/dashboard.html)** — Protected dashboard showing mock stats (hardcoded in route)

### Styling
- **[static/css/custom.css](static/css/custom.css)** — Bootstrap overrides and custom styles
  - Gradient maturity card, card hover animations, custom button colors
  - Stat card shadow and transform effects, responsive chart height

## Setup & Running

### Initial Setup
```bash
cd /home/labuser/Day2
pip install -r requirements.txt
```

### Running the App
```bash
python app.py
# Server runs on http://127.0.0.1:5000
```
Development mode is enabled by default (`debug=True`). Disable for production.

### Testing Key Routes
- **Calculator**: POST to `/` with form fields `monthly_amount`, `annual_rate`, `years`
- **Admin Login**: POST to `/admin/login` with `username`, `password`
- **Admin Dashboard**: GET `/admin/dashboard` (redirects to login if not authenticated)
- **Logout**: GET `/admin/logout` clears session

Example formula validation (10k/month @ 12% for 10 years):
- Total Invested: ₹12,00,000
- Estimated Returns: ₹11,23,391
- Expected Maturity: ₹23,23,391 (industry benchmark)

## Key Implementation Details

### Flash Messages
Flask's `get_flashed_messages(with_categories=true)` is used for alerts across routes. Categories are mapped to Bootstrap alert classes (`danger`, `success`, `warning`, `info`).

### Session Management
The `app.secret_key` must remain configured for session encryption. In production, replace with a strong random key and store in environment variables.

### Admin Credentials
Hardcoded in [app.py](app.py) lines 7–8. For future enhancements, move to environment variables or a database.

### Chart Data Passing
Jinja2 filters (`| list | tojson`) convert Python lists to JSON for JavaScript. The chart script accesses `labels`, `invested`, and `values` arrays directly.

### Input Validation
- Monthly amount and years must be positive; rate can be zero
- ValueError and KeyError caught on form submission; invalid inputs trigger flash messages
- Yearly breakdown calculated up to `years` (1 to years inclusive)

## Common Development Tasks

### Adding a New Route
1. Define the route function in [app.py](app.py) after existing routes
2. Create or use an existing template in `templates/`
3. For protected routes, check `session.get('admin_logged_in')` at the start; redirect to login if missing
4. Use `flash()` for user feedback; render template with context dict

### Modifying the SIP Formula
Edit the `calculate_sip()` function in [app.py](app.py) lines 11–35. The formula is standard; changes should be validated against financial calculators.

### Updating Admin Stats
Modify the `stats` dict in the `admin_dashboard()` route ([app.py](app.py) lines 88–104). Currently hardcoded; replace with database queries for production.

### Styling Tweaks
Edit [static/css/custom.css](static/css/custom.css). Bootstrap utility classes are available directly in templates; custom CSS should be limited to non-utility overrides.

## Database & State
Currently, no database is used. All admin stats are hardcoded mock data. Recent calculations are not persisted; each page load shows the same 4 records. For production, integrate a database (SQLAlchemy + SQLite/PostgreSQL) and store calculations per user session.

## Environment & Dependencies
- **Python 3.14+** (system venv at `~/venv` is pre-activated)
- **Flask** (single dependency in `requirements.txt`)
- **Bootstrap 5** and **Chart.js** loaded via CDN (no npm install needed)

## Security Notes
- `app.secret_key` is a placeholder; change in production
- Admin credentials are hardcoded; implement proper authentication for real use
- No CSRF protection beyond Flask's session handling; add `flask-wtf` if forms expand
- No rate limiting on login attempts
- Numbers in admin stats are demo values; no real user data is stored
