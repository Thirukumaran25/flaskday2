from flask import Flask, request, redirect, url_for

app = Flask(__name__)

feedback_list = []


@app.route('/feedback-form')
def feedback_form():
    return '''
        <h2>Customer Feedback Form</h2>
        <form action="/submit-feedback" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Email: <input type="email" name="email" required><br><br>
            Message:<br>
            <textarea name="message" rows="5" cols="40" required></textarea><br><br>
            <input type="submit" value="Submit Feedback">
        </form>
    '''


@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')


    feedback_list.append({'name': name, 'email': email, 'message': message})
    return redirect(url_for('thank_you'))


@app.route('/thank-you')
def thank_you():
    return '<h2>Thank you for your feedback!</h2><p><a href="/feedbacks">View all feedbacks</a></p>'


@app.route('/feedbacks')
def feedbacks():
    user_filter = request.args.get('user')
    output = '<h2>Feedback Submissions</h2><ul>'

    for fb in feedback_list:
        if not user_filter or fb['name'].lower() == user_filter.lower():
            output += f"<li><b>{fb['name']}</b> ({fb['email']}): {fb['message']}</li>"

    output += '</ul>'
    return output or "<p>No feedback found.</p>"


@app.route('/user/<username>')
def user_profile(username):
    return f"<h2>Hello, {username.title()}!</h2><p>Welcome to your profile page.</p>"

if __name__ == '__main__':
    app.run(debug=True)
