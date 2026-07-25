from flask import Flask, render_template, request, session, redirect, url_for, flash
import math

app = Flask(__name__)
app.secret_key = 'sip-demo-secret-key-change-in-prod'

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin123'


def calculate_sip(monthly_amount, annual_rate, years):
    """Calculate SIP returns using the standard formula."""
    i = annual_rate / 12 / 100
    n = years * 12

    maturity = monthly_amount * (((1 + i) ** n - 1) / i) * (1 + i)
    total_invested = monthly_amount * n
    returns = maturity - total_invested

    yearly_breakdown = []
    for y in range(1, years + 1):
        months = y * 12
        val = monthly_amount * (((1 + i) ** months - 1) / i) * (1 + i)
        yearly_breakdown.append({
            'year': y,
            'invested': round(monthly_amount * months, 2),
            'value': round(val, 2)
        })

    return {
        'total_invested': round(total_invested, 2),
        'estimated_returns': round(returns, 2),
        'maturity_value': round(maturity, 2),
        'yearly_breakdown': yearly_breakdown
    }


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        try:
            monthly = float(request.form['monthly_amount'])
            rate = float(request.form['annual_rate'])
            years = int(request.form['years'])

            if monthly <= 0 or rate < 0 or years <= 0:
                flash('Please enter valid positive numbers.', 'danger')
            else:
                result = calculate_sip(monthly, rate, years)
        except (ValueError, KeyError):
            flash('Please fill in all fields with valid numbers.', 'danger')

    return render_template('index.html', result=result)


@app.route('/admin', methods=['GET'])
def admin_redirect():
    return redirect(url_for('admin_login'))


@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin_logged_in'):
        return redirect(url_for('admin_dashboard'))

    error = None
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            flash('Welcome to the Admin Dashboard!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            error = 'Invalid username or password. Try admin / admin123'

    return render_template('admin/login.html', error=error)


@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        flash('Please log in to access the dashboard.', 'warning')
        return redirect(url_for('admin_login'))

    stats = {
        'total_users': 1284,
        'calculations_done': 8742,
        'popular_amounts': [
            {'amount': 5000, 'frequency': 342},
            {'amount': 10000, 'frequency': 1205},
            {'amount': 15000, 'frequency': 892},
            {'amount': 25000, 'frequency': 654},
            {'amount': 50000, 'frequency': 421},
        ],
        'recent_calculations': [
            {'user': 'user_001', 'amount': 10000, 'rate': 12, 'years': 10, 'maturity': 2323391},
            {'user': 'user_002', 'amount': 5000, 'rate': 10, 'years': 5, 'maturity': 387244},
            {'user': 'user_003', 'amount': 25000, 'rate': 14, 'years': 20, 'maturity': 30122628},
            {'user': 'user_004', 'amount': 15000, 'rate': 11, 'years': 8, 'maturity': 1752889},
        ]
    }
    return render_template('admin/dashboard.html', stats=stats)


@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('admin_login'))


if __name__ == '__main__':
    app.run(debug=True)
