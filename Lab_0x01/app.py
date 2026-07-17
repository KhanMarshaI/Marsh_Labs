from flask import Flask, render_template, request, session, redirect, url_for
from Lab_0x01.utils import generate_otp, logger, secrets, update_password
import sys, signal

app = Flask(__name__)
# Instead of trying to clear each session just rotate the secret key and everything invalidates 
app.secret_key = secrets.token_urlsafe(32)

# Currently this approach will cause issues as we are trying to clear sessions outside
# of request context, so how does FLASK know which client session you want to be cleared?
# def clear_sessions(signum, frame):
#     logger.critical(f"\n{signum} - Ctrl+C detected! Cleaning up sessions before shutting down...")
#     session.clear()
#     sys.exit(0)

# signal.signal(signal.SIGINT, clear_sessions)
# signal.signal(signal.SIGTERM, clear_sessions)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == "POST":
        email = request.form.get('email')
        otp = str(generate_otp())
        session['reset_email'] = email
        session['reset_otp'] = otp
        return redirect(url_for('verify_otp'))
    return render_template('forgot_password.html')

@app.route('/verify_otp', methods=['GET', 'POST'])
def verify_otp():
    email = session.get('reset_email')
    otp = session.get('reset_otp')

    # prevent anyone trying to bypass forgot_password step
    if not email or not otp:
        return redirect(url_for('forgot_password'))

    if request.method == "POST":
        form_otp = request.form.get('OTP')
        if form_otp == otp:
            # we will delete the OTP to prevent anyone trying to reuse it again
            session.pop('reset_otp', '[!] Reset OTP key wasn\'t found, did someone change it?')
            session['canResetPassword'] = True
            return redirect(url_for('reset_password'))
        else:
            return render_template('verify_otp.html', email=email, error='Incorrect OTP, try again.')
    return render_template('verify_otp.html', email=email)

@app.route('/reset_password', methods=['GET', 'POST'])
def reset_password():
    if not session.get('canResetPassword'): # prevent forced browsing / direct object reference
        return redirect(url_for('forgot_password'))

    if request.method == "POST":
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        if password == confirm_password:
            update_password(password)
            session.pop('canResetPassword', '[!] Reset Flag wasn\'t found, did someone change it?')
            return render_template('index.html', lab_solved=True) # there's a condition inside the html page to render the banner
        else:
            return render_template('password_creation.html', error='Password don\'t match.')
    return render_template('password_creation.html')