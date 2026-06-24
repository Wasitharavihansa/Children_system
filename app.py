from flask import Flask, render_template, request, redirect
import pyodbc

app = Flask(__name__)

# SQL Server Connection
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=DESKTOP-SVEVGTR\SQLEXPRESS;'
    'DATABASE=ChildrenDB;'
    'Trusted_Connection=yes;'
)

@app.route('/')
def index():
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Children")
    children = cursor.fetchall()

    return render_template('index.html', children=children)


@app.route('/add', methods=['GET', 'POST'])
def add_child():

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        grade = request.form['grade']
        email = request.form['email']

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Children(Name, Age, Grade, Email)
            VALUES (?, ?, ?, ?)
        """, (name, age, grade, email))

        conn.commit()

        return redirect('/')

    return render_template('children_add.html')


if __name__ == '__main__':
    app.run(debug=True)