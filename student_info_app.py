from flask import Flask, render_template_string, request

app = Flask(__name__)

students = []

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Student Information</title>
</head>
<body>
    <h1>Student Information Form</h1>
    <form method="post">
        Name: <input type="text" name="name" required><br>
        Age: <input type="number" name="age" required><br>
        Grade: <input type="text" name="grade" required><br>
        <input type="submit" value="Add Student">
    </form>
    <h2>Student List</h2>
    <ul>
    {% for student in students %}
        <li>{{ student['name'] }} - Age: {{ student['age'] }}, Grade: {{ student['grade'] }}</li>
    {% endfor %}
    </ul>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def student_info():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        grade = request.form['grade']
        students.append({'name': name, 'age': age, 'grade': grade})
    return render_template_string(HTML, students=students)

if __name__ == '__main__':
    app.run(debug=True)
