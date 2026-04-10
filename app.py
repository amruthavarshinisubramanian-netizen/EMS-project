from flask import Flask, render_template, request, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"

# DB connection
def get_db_connection():
    conn = sqlite3.connect('ems.db')
    conn.row_factory = sqlite3.Row
    return conn

# LOGIN
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM admins WHERE username=? AND password=?",
            (u, p)
        ).fetchone()
        conn.close()

        if user:
            session['admin'] = u
            return redirect('/dashboard')
        else:
            return "Invalid Login"

    return render_template('login.html')


# DASHBOARD
@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/')

    conn = get_db_connection()
    data = conn.execute("SELECT * FROM employees").fetchall()
    conn.close()

    return render_template('dashboard.html', employees=data)


# ADD
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        dept = request.form['department']

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO employees (name, email, phone, department) VALUES (?, ?, ?, ?)",
            (name, email, phone, dept)
        )
        conn.commit()
        conn.close()

        return redirect('/dashboard')

    return render_template('add_employee.html')


# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM employees WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/dashboard')


# EDIT
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db_connection()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        dept = request.form['department']

        conn.execute(
            "UPDATE employees SET name=?, email=?, phone=?, department=? WHERE id=?",
            (name, email, phone, dept, id)
        )
        conn.commit()
        conn.close()
        return redirect('/dashboard')

    emp = conn.execute("SELECT * FROM employees WHERE id=?", (id,)).fetchone()
    conn.close()

    return render_template('edit_employee.html', emp=emp)


# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


# RUN
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))