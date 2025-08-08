from flask import Flask, request, redirect, url_for

app = Flask(__name__)

mood_logs = []


@app.route('/log-mood', methods=['GET'])
def log_mood_form():
    return '''
        <h2>Daily Mood Logger</h2>
        <form action="/mood-result" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Mood: 
            <select name="mood">
                <option value="happy">Happy</option>
                <option value="sad">Sad</option>
                <option value="angry">Angry</option>
                <option value="anxious">Anxious</option>
                <option value="excited">Excited</option>
            </select><br><br>
            Reason:<br>
            <textarea name="reason" rows="4" cols="30" required></textarea><br><br>
            <input type="submit" value="Log Mood">
        </form>
    '''


@app.route('/mood-result', methods=['POST'])
def mood_result():
    name = request.form.get('name')
    mood = request.form.get('mood')
    reason = request.form.get('reason')

    mood_logs.append({
        'name': name,
        'mood': mood,
        'reason': reason
    })
    return redirect(url_for('thank_you', name=name))



@app.route('/thank-you/<name>')
def thank_you(name):
    return f"<h3>Thank you, {name.title()}! Your mood has been logged.</h3>"



@app.route('/logs')
def view_logs():
    mood_filter = request.args.get('mood', '').lower()

    filtered_logs = [
        log for log in mood_logs
        if not mood_filter or log['mood'].lower() == mood_filter
    ]

    if not filtered_logs:
        return f"<p>No mood logs found for mood: <b>{mood_filter}</b>.</p>"

    output = f"<h2>Mood Logs{' - ' + mood_filter.title() if mood_filter else ''}</h2><ul>"
    for entry in filtered_logs:
        output += f"<li><b>{entry['name'].title()}</b> felt <i>{entry['mood']}</i> - {entry['reason']}</li>"
    output += "</ul>"
    return output
