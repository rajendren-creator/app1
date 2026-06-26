from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_flash_messages'

# Mock database to store users: { username: hashed_password }
USER_DATABASE = {}

@app.route('/')
def home():
    return '<h1>Welcome! Go to <a href="/register">/register</a> to create an account.</h1>'

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username').strip()
        email = request.form.get('email').strip()
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # Basic Validation
        if not username or not email or not password:
            flash('All fields are required!', 'danger')
            return redirect(url_for('register'))

        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('register'))

        if username in USER_DATABASE:
            flash('Username already exists!', 'danger')
            return redirect(url_for('register'))

        # Securely hash the password before storing it
        hashed_password = generate_password_hash(password)
        USER_DATABASE[username] = {
            "email": email,
            "password": hashed_password
        }

        flash('Registration successful! You can now log in (mocked).', 'success')
        print(f"Current Database State: {USER_DATABASE}") # View in console
        return redirect(url_for('register'))

    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)