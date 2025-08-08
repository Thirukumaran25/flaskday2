from flask import Flask, request, redirect, url_for, flash, render_template_string

app = Flask(__name__)
app.secret_key = 'secret'  


@app.route('/contact')
def contact_form():
    return '''
        <h2>Contact Us</h2>
        <form action="/submit?source=homepage" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Email: <input type="email" name="email" required><br><br>
            Department:
            <select name="department">
                <option value="sales">Sales</option>
                <option value="support">Support</option>
                <option value="hr">HR</option>
            </select><br><br>
            Message:<br>
            <textarea name="message" rows="5" cols="30" required></textarea><br><br>
            <input type="submit" value="Send">
        </form>
        <p><a href="/contact/sales">Sales Page</a> | <a href="/contact/support">Support Page</a> | <a href="/contact/hr">HR Page</a></p>
    '''


@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    department = request.form.get('department')
    message = request.form.get('message')
    source = request.args.get('source', 'unknown')

    print(f"[LOG] Message from {name} ({email}) to {department.upper()} department. Source: {source}")
    print(f"Message: {message}\n")

    flash(f"Thanks {name}, your message to the {department.upper()} department has been received.")
    return redirect(url_for('thank_you'))


@app.route('/contact/thank-you')
def thank_you():
    messages = ""
    for msg in get_flashed_messages():
        messages += f"<p><b>{msg}</b></p>"
    return messages or "<p>Thank you!</p>"


@app.route('/contact/<department>')
def department_page(department):
    return f'''
        <h2>Welcome to the {department.title()} Department</h2>
        <p>This page is dedicated to all {department.title()}-related queries.</p>
        <a href="/contact">Go back to contact form</a>
    '''


from flask import get_flashed_messages

if __name__ == '__main__':
    app.run(debug=True)
