from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from mysql.connector import Error
import os

template_dir = os.path.join(os.getcwd(), 'templates')
app = Flask(__name__, template_folder=template_dir)
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",              
            password="shalini",       
            database="feedbackdb",    
            connection_timeout=5
        )
        return conn
    except Error as e:
        print("Error connecting to MySQL:", e)
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    conn = get_db_connection()
    if conn is None:
        return "Database connection failed. Check MySQL server and credentials."

    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)",
        (name, email, message)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect(url_for('admin'))

@app.route('/admin')
def admin():
    conn = get_db_connection()
    if conn is None:
        return "Database connection failed. Check MySQL server and credentials."

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM feedback")
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('admin.html', feedbacks=data)

if __name__ == '__main__':
    app.run(debug=True)
