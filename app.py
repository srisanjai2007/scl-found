
from flask import Flask, render_template, request, redirect, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "smart_campus_key"

def get_db():
    conn = sqlite3.connect("campus.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            register_number TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

        full_name = request.form["full_name"]
        username = request.form["username"]
        email = request.form["email"]
        register_number = request.form["register_number"]
        department = request.form["department"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = get_db()

        try:
            conn.execute("""
                INSERT INTO students
                (full_name, username, email,
                 register_number, department, password)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                full_name, username, email,
                register_number, department, hashed_password
            ))

            conn.commit()
            flash("Registration successful!")

        except sqlite3.IntegrityError:
            flash("Username, email or register number already exists!")

        finally:
            conn.close()

        return redirect("/register")

    return render_template("register.html")


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
