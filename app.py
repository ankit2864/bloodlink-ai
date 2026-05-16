from flask import Flask, render_template, request
import sqlite3
from flask import flash, redirect
app = Flask(__name__)
app.secret_key = "secret123"

donors = []
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            blood TEXT,
            location TEXT,
            phone TEXT
        )
    ''')

    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        blood = request.form['blood']
        location = request.form['location']
        phone = request.form['phone']

        # ❌ Error → same page pe show hoga
        if not name or not phone or not blood or not location:
            return render_template("register.html", error="All fields are required!")

        if len(phone) != 10 or not phone.isdigit():
            return render_template("register.html", error="Invalid phone number!")

        # ✅ Save data
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO donors (name, blood, location, phone) VALUES (?, ?, ?, ?)",
            (name, blood, location, phone)
        )

        conn.commit()
        conn.close()

        # ✅ Success page
        return render_template("success.html", name=name)

    return render_template("register.html")
@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        blood = request.form['blood']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name, blood, location, phone FROM donors WHERE blood = ?",
            (blood,)
        )

        data = cursor.fetchall()
        conn.close()

        donors = []
        for d in data:
            donors.append({
                "name": d[0],
                "blood": d[1],
                "location": d[2],
                "phone": d[3]
            })

        return render_template("search.html", donors=donors)

    return render_template("search.html", donors=[])
@app.route('/help')
def help():
    return render_template('help.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)