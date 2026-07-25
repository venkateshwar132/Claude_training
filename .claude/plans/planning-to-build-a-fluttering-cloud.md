# SIP Calculator + Admin Panel — Implementation Plan

## Context
Build a Systematic Investment Plan (SIP) calculator web app from scratch in `/home/labuser/Day2` (currently empty). The app has two parts: a public SIP calculator where users enter investment details and see projected returns, and a password-protected admin panel showing dummy usage statistics.

**Tech Stack: Flask + Bootstrap 5 (CDN) + Chart.js (CDN)**
- Flask handles routing, session-based auth, and server-side SIP computation
- Bootstrap 5 via CDN gives a professional responsive UI with zero build tooling
- Chart.js via CDN adds an interactive year-by-year growth chart — no server-side image generation needed
- Single `pip install flask` is the only setup step

---

## File Structure

```
/home/labuser/Day2/
├── app.py                    # All routes + SIP formula + session auth
├── requirements.txt          # flask
├── templates/
│   ├── base.html             # Bootstrap CDN, navbar, flash messages, Chart.js CDN
│   ├── index.html            # Public SIP calculator page
│   └── admin/
│       ├── login.html        # /admin/login
│       └── dashboard.html    # /admin/dashboard (protected)
└── static/
    └── css/
        └── custom.css        # Minimal style overrides
```

---

## Implementation Steps

### 1. `requirements.txt`
Single line: `flask`
Run: `pip install flask`

### 2. `app.py` — backend (4 sections)

**Config:**
```python
from flask import Flask, render_template, request, session, redirect, url_for, flash
import math

app = Flask(__name__)
app.secret_key = 'sip-demo-secret-key-change-in-prod'
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'
```

**SIP formula function** `calculate_sip(monthly_amount, annual_rate, years)`:
- `i = annual_rate / 12 / 100`, `n = years * 12`
- `maturity = monthly_amount * (((1 + i)**n - 1) / i) * (1 + i)`
- Returns dict: `total_invested`, `estimated_returns`, `maturity_value`, `yearly_breakdown` (list per year for chart)

**Routes:**
| Route | Method | Behavior |
|-------|--------|----------|
| `/` | GET/POST | SIP calculator; POST runs formula, passes result to template |
| `/admin` | GET | Redirect to `/admin/login` |
| `/admin/login` | GET/POST | Show form; POST validates dummy creds, sets `session['admin_logged_in']` |
| `/admin/dashboard` | GET | Protected — check session, show mock stats |
| `/admin/logout` | GET | Clear session, flash message, redirect to login |

**Mock admin stats** (hardcoded in the dashboard route):
- total_users: 1284, calculations_done: 8742
- popular_amounts: [5000, 10000, 15000, 25000, 50000]
- recent_calculations: 3 rows with user/amount/rate/years/maturity

### 3. `templates/base.html`
- Bootstrap 5 CDN in `<head>`, Chart.js CDN before `</body>`
- Navbar: brand "SIP Calculator", "Admin" link to `/admin/login`
- Flash messages block using `get_flashed_messages(with_categories=true)` → Bootstrap alerts
- `{% block content %}{% endblock %}` and `{% block extra_scripts %}{% endblock %}`

### 4. `templates/index.html`
1. Hero heading + subtitle
2. Bootstrap card with 3-input form: monthly amount (₹), annual return rate (%), investment years
3. `{% if result %}` — 3 stat cards: Total Invested (blue), Estimated Returns (green), Maturity Value (gradient purple/large)
4. `{% if result %}` — `<canvas id="sipChart">` + inline Chart.js script building a grouped bar chart from `result.yearly_breakdown`

Chart.js data wiring pattern:
```html
const labels = {{ result.yearly_breakdown | map(attribute='year') | list | tojson }};
const invested = {{ result.yearly_breakdown | map(attribute='invested') | list | tojson }};
const values = {{ result.yearly_breakdown | map(attribute='value') | list | tojson }};
```

### 5. `templates/admin/login.html`
- Centered card, username + password fields
- `{% if error %}` → Bootstrap danger alert
- Submit → POST to same route

### 6. `templates/admin/dashboard.html`
- Row 1: Two big stat cards (Total Users, Calculations Done)
- Row 2: "Popular Investment Amounts" — Bootstrap table
- Row 3: "Recent Calculations" — striped Bootstrap table (user, amount, rate, years, maturity)
- "Logout" button top-right → `/admin/logout`

### 7. `static/css/custom.css`
```css
.stat-card { box-shadow: 0 4px 15px rgba(0,0,0,0.08); border-radius: 12px; }
.maturity-card { background: linear-gradient(135deg, #667eea, #764ba2); color: white; }
body { background-color: #f8f9fa; }
.chart-container { position: relative; height: 350px; }
```

---

## Verification

```bash
cd /home/labuser/Day2
pip install flask
python app.py
# → Running on http://127.0.0.1:5000
```

**Test cases:**
| Route | What to verify |
|-------|----------------|
| `http://127.0.0.1:5000/` | Form renders; submit P=10000, rate=12, years=10 → maturity ~₹23.23L |
| `/admin` | Redirects to `/admin/login` |
| `/admin/login` with wrong creds | Shows "Invalid credentials" error inline |
| `/admin/login` with `admin`/`admin123` | Redirects to dashboard |
| `/admin/dashboard` (not logged in) | Redirects to login with flash warning |
| `/admin/logout` | Clears session, flash "logged out", back to login |

**Formula spot-check:**  
P=10,000 · rate=12% · 10 years → maturity ≈ ₹23,23,391 (widely cited benchmark)
