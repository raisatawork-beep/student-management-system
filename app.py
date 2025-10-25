from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)

# --- MODELS ---
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    course = db.Column(db.String(100), nullable=False)

# --- ROUTES ---
@app.route('/')
def index():
    students = Student.query.all()
    return render_template('students.html', students=students)


# @app.route('/')
# def index():
#     students = Student.query.all()
#     print(students)  # <-- This will print to the terminal
#     return render_template('students.html', students=students)

# @app.route('/')
# def index():
#     students = [{"id":1,"name":"Test","email":"test@example.com","course":"Math"}]
#     return render_template('students.html', students=students)



@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']
    new_student = Student(name=name, email=email, course=course)
    db.session.add(new_student)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/update/<int:id>', methods=['POST'])
def update_student(id):
    student = Student.query.get(id)
    student.name = request.form['name']
    student.email = request.form['email']
    student.course = request.form['course']
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
