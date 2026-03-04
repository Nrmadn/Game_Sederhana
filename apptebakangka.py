from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'tebak-angka-secret'

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ""
    if 'number' not in session:
        session['number'] = random.randint(1, 100)
        session['attempts'] = 0

    if request.method == 'POST':
        try:
            guess = int(request.form['guess'])
            session['attempts'] += 1

            if guess < 1 or guess > 100:
                message = "🚫 Angka harus antara 1 - 100."
            elif guess < session['number']:
                message = "🔼 Terlalu kecil."
            elif guess > session['number']:
                message = "🔽 Terlalu besar."
            else:
                message = f"🎉 Benar! Kamu menebak angka {session['number']} dalam {session['attempts']} percobaan."
                session.pop('number')
                session.pop('attempts')
        except ValueError:
            message = "❗ Masukkan angka yang valid."

    return render_template('index.html', message=message)

if __name__ == '__main__':
    app.run(debug=True)
