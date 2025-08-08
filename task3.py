from flask import Flask, request, redirect, url_for

app = Flask(__name__)


guest_list = []


@app.route('/rsvp', methods=['GET'])
def rsvp_form():
    return '''
        <h2>Event RSVP</h2>
        <form action="/rsvp-confirm" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Email: <input type="email" name="email" required><br><br>
            Attending:
            <select name="attending">
                <option value="yes">Yes</option>
                <option value="no">No</option>
            </select><br><br>
            <input type="submit" value="Submit RSVP">
        </form>
    '''


@app.route('/rsvp-confirm', methods=['POST'])
def rsvp_confirm():
    name = request.form.get('name')
    email = request.form.get('email')
    attending = request.form.get('attending')

    guest_list.append({
        'name': name,
        'email': email,
        'attending': attending.lower()
    })

    return redirect(url_for('thank_you', name=name))


@app.route('/thank-you/<name>')
def thank_you(name):
    return f"<h2>Thank you, {name.title()}! We’ve recorded your RSVP.</h2><a href='/guests'>View Guest List</a>"



@app.route('/guests')
def list_guests():
    filter_attending = request.args.get('attending') 
    filtered_guests = guest_list

    if filter_attending:
        filtered_guests = [g for g in guest_list if g['attending'] == filter_attending.lower()]

    if not filtered_guests:
        return "<p>No guests found.</p>"

    output = "<h2>Guest List</h2><ul>"
    for guest in filtered_guests:
        output += f"<li>{guest['name']} – {guest['attending'].title()}</li>"
    output += "</ul>"

    return output
