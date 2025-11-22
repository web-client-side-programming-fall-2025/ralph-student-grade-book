from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []  # list of student names
grades = {}  # { "Jamal": [90, 85, 100], ... }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def manage_students():
    if request.method == "POST":
        name = request.form.get("student_name")
        if name and name not in students:
            students.append(name)
            grades[name] = []
        return redirect("/students")
    return render_template("students.html", students=students, grades=grades)


@app.route("/add_grade", methods=["POST"])
def add_grade():
    name = request.form.get("student")
    grade = request.form.get("grade")

    if name in students and grade.isdigit():
        grades[name].append(int(grade))

    return redirect("/students")


@app.route("/averages")
def averages_page():
    averages = {
        s: (sum(g) / len(g) if len(g) > 0 else 0)
        for s, g in grades.items()
    }
    return render_template("averages.html", averages=averages)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
