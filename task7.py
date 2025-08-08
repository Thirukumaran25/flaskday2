from flask import Flask, request, redirect, url_for

app = Flask(__name__)


courses = [
    {'code': 'CS101', 'name': 'Intro to Computer Science', 'dept': 'CS'},
    {'code': 'CS102', 'name': 'Data Structures', 'dept': 'CS'},
    {'code': 'MATH201', 'name': 'Calculus I', 'dept': 'Math'},
    {'code': 'ENG101', 'name': 'English Literature', 'dept': 'ENG'},
    {'code': 'CS103', 'name': 'Algorithms', 'dept': 'CS'}
]



@app.route('/courses')
def list_courses():
    dept_filter = request.args.get('dept')
    filtered = [c for c in courses if not dept_filter or c['dept'].lower() == dept_filter.lower()]

    if not filtered:
        return f"<h3>No courses found for department: {dept_filter}</h3>"

    output = "<h2>Available Courses</h2><ul>"
    for course in filtered:
        output += f"<li>{course['code']}: {course['name']} ({course['dept']})</li>"
    output += "</ul>"

    return output + '<p>Filter by department: <code>?dept=CS</code>, <code>?dept=Math</code></p>'



@app.route('/register', methods=['GET'])
def registration_form():
    return '''
        <h2>Course Registration</h2>
        <form action="/register" method="POST">
            Student Name: <input type="text" name="name" required><br><br>
            Course Code: <input type="text" name="course" required><br><br>
            <input type="submit" value="Register">
        </form>
    '''



@app.route('/register', methods=['POST'])
def handle_registration():
    name = request.form.get('name')
    course = request.form.get('course')
    
    print(f"[LOG] Student {name} registered for course {course}")
    
    return redirect(url_for('confirm_registration', name=name))



@app.route('/confirm-registration/<name>')
def confirm_registration(name):
    return f"<h2>Thank you, {name.title()}! Your registration has been received.</h2>"

if __name__ == '__main__':
    app.run(debug=True)
