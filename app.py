from flask import Flask, render_template, request, redirect, session, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = "secret123"

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'ems_db'

mysql = MySQL(app)

@app.route('/', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM admins WHERE username=%s AND password=%s",(u,p))
        data = cur.fetchone()
        cur.close()
        if data:
            session['admin']=u
            return redirect('/dashboard')
        else:
            flash("Invalid Login")
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/')
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM employees")
    data = cur.fetchall()
    cur.close()
    return render_template('dashboard.html',employees=data)

@app.route('/add',methods=['GET','POST'])
def add():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        phone=request.form['phone']
        dept=request.form['department']
        cur=mysql.connection.cursor()
        cur.execute("INSERT INTO employees(name,email,phone,department) VALUES(%s,%s,%s,%s)",
                    (name,email,phone,dept))
        mysql.connection.commit()
        return redirect('/dashboard')
    return render_template('add_employee.html')

@app.route('/delete/<int:id>')
def delete(id):
    cur=mysql.connection.cursor()
    cur.execute("DELETE FROM employees WHERE id=%s",(id,))
    mysql.connection.commit()
    return redirect('/dashboard')

@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit(id):
    cur=mysql.connection.cursor()
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        phone=request.form['phone']
        dept=request.form['department']
        cur.execute("UPDATE employees SET name=%s,email=%s,phone=%s,department=%s WHERE id=%s",
                    (name,email,phone,dept,id))
        mysql.connection.commit()
        return redirect('/dashboard')
    cur.execute("SELECT * FROM employees WHERE id=%s",(id,))
    data=cur.fetchone()
    return render_template('edit_employee.html',emp=data)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__=="__main__":
    import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))