from flask import Flask, request, redirect, url_for

app = Flask(__name__)


applications = []


@app.route('/apply')
def apply():
    return '''
        <h2>Job Application Form</h2>
        <form action="/submit-application" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Email: <input type="email" name="email" required><br><br>
            Position:
            <select name="position">
                <option value="Python Developer">Python Developer</option>
                <option value="Web Designer">Web Designer</option>
                <option value="Data Analyst">Data Analyst</option>
            </select><br><br>
            <input type="submit" value="Apply">
        </form>
    '''



@app.route('/submit-application', methods=['POST'])
def submit_application():
    name = request.form.get('name')
    email = request.form.get('email')
    position = request.form.get('position')

    applications.append({
        'name': name,
        'email': email,
        'position': position
    })

    return redirect(url_for('application_status'))



@app.route('/application-status')
def application_status():
    return '''
        <h2>Application Received!</h2>
        <p>Thank you for applying. We’ll get back to you soon.</p>
        <a href="/applications">View All Applications</a>
    '''



@app.route('/applications')
def list_applications():
    position_filter = request.args.get('position')
    filtered = [a for a in applications if not position_filter or a['position'].lower() == position_filter.lower()]

    if not filtered:
        return "<p>No applications found for that position.</p>"

    output = "<h2>Applications</h2><ul>"
    for app_data in filtered:
        output += f"<li>{app_data['name']} ({app_data['email']}) - {app_data['position']}</li>"
    output += "</ul>"

    return output



@app.route('/applicant/<name>')
def applicant_detail(name):
    for app_data in applications:
        if app_data['name'].lower() == name.lower():
            return f'''
                <h2>Applicant: {app_data['name']}</h2>
                <p><b>Email:</b> {app_data['email']}</p>
                <p><b>Position Applied:</b> {app_data['position']}</p>
                <a href="/applications">Back to Applications</a>
            '''
    return f"<p>No applicant named {name} found.</p>", 404

if __name__ == '__main__':
    app.run(debug=True)
