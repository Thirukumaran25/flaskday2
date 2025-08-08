from flask import Flask, request, redirect, url_for

app = Flask(__name__)


travel_deals = [
    {'destination': 'paris', 'price': '$800'},
    {'destination': 'london', 'price': '$750'},
    {'destination': 'tokyo', 'price': '$1200'},
    {'destination': 'paris', 'price': '$850'},
    {'destination': 'new york', 'price': '$500'}
]


@app.route('/booking', methods=['GET'])
def booking_form():
    return '''
        <h2>Travel Booking Enquiry</h2>
        <form action="/booking" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Destination: <input type="text" name="destination" required><br><br>
            Travel Date: <input type="date" name="travel_date" required><br><br>
            <input type="submit" value="Submit Booking">
        </form>
        <br>
        <p>Looking for deals? Try <a href="/deals?destination=paris">/deals?destination=paris</a></p>
    '''


@app.route('/booking', methods=['POST'])
def handle_booking():
    name = request.form.get('name')
    return redirect(url_for('confirm_booking', name=name))


@app.route('/booking/confirm/<name>')
def confirm_booking(name):
    return f"<h2>Thank you, {name.title()}! Your travel enquiry has been received.</h2>"



@app.route('/deals')
def show_deals():
    destination_filter = request.args.get('destination', '').lower()
    filtered = [deal for deal in travel_deals if deal['destination'] == destination_filter]

    if not filtered:
        return f"<p>No deals found for destination: {destination_filter.title()}</p>"

    output = f"<h2>Deals for {destination_filter.title()}</h2><ul>"
    for deal in filtered:
        output += f"<li>{deal['destination'].title()} - {deal['price']}</li>"
    output += "</ul>"

    return output
