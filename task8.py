from flask import Flask, request, redirect, url_for

app = Flask(__name__)

bug_reports = []
bug_id_counter = 1  



@app.route('/report', methods=['GET'])
def show_report_form():
    return '''
        <h2>Submit a Bug Report</h2>
        <form action="/submit-report" method="POST">
            Title: <input type="text" name="title" required><br><br>
            Description:<br>
            <textarea name="description" rows="5" cols="30" required></textarea><br><br>
            Priority:
            <select name="priority">
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
            </select><br><br>
            <input type="submit" value="Report Bug">
        </form>
    '''


@app.route('/submit-report', methods=['POST'])
def submit_report():
    global bug_id_counter

    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority')


    bug_reports.append({
        'id': bug_id_counter,
        'title': title,
        'description': description,
        'priority': priority.lower()
    })
    bug_id_counter += 1

    return redirect(url_for('report_confirm'))



@app.route('/report-confirm')
def report_confirm():
    return "<h3>Thank you! Your bug report has been submitted.</h3>"



@app.route('/bugs')
def list_bugs():
    priority_filter = request.args.get('priority', '').lower()
    filtered = [b for b in bug_reports if not priority_filter or b['priority'] == priority_filter]

    if not filtered:
        return f"<p>No bugs found with priority: {priority_filter}</p>"

    output = "<h2>Bug Reports</h2><ul>"
    for bug in filtered:
        output += f'<li><a href="/bug/{bug["id"]}">{bug["title"]}</a> - Priority: {bug["priority"].capitalize()}</li>'
    output += "</ul>"
    return output



@app.route('/bug/<int:bug_id>')
def show_bug(bug_id):
    bug = next((b for b in bug_reports if b['id'] == bug_id), None)
    if bug:
        return f'''
            <h2>Bug ID #{bug["id"]}</h2>
            <p><b>Title:</b> {bug["title"]}</p>
            <p><b>Description:</b> {bug["description"]}</p>
            <p><b>Priority:</b> {bug["priority"].capitalize()}</p>
            <a href="/bugs">Back to bug list</a>
        '''
    else:
        return f"<p>No bug found with ID {bug_id}</p>", 404


if __name__ == '__main__':
    app.run(debug=True)
