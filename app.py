from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# -------------------------
# database helper
# -------------------------
def get_db_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn


# -------------------------
# home page
# -------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# insert data
# -------------------------
@app.route("/add", methods=["POST"])
def add():

    name = request.form["name"]
    marks = request.form["marks"]

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, marks) VALUES (?, ?)",
        (name, marks)
    )

    conn.commit()
    conn.close()

    return redirect("/view")


# -------------------------
# show all students
# -------------------------
@app.route("/view")
def view():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template("view.html", students=students)
@app.route("/edit/<int:id>")
def edit(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE id = ?", (id,))
    student = cursor.fetchone()

    conn.close()

    return render_template("edit.html", student=student)

@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    name = request.form["name"]
    marks = request.form["marks"]

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET name=?, marks=? WHERE id=?",
        (name, marks, id)
    )

    conn.commit()
    conn.close()

    return redirect("/view")
@app.route("/delete/<int:id>")
def delete(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/view")




# -------------------------
# create table once
# -------------------------
def create_table():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            marks INTEGER
        )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=5000)

