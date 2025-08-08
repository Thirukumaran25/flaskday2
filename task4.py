from flask import Flask, request, redirect, url_for

app = Flask(__name__)


votes = {}


@app.route('/poll', methods=['GET'])
def show_poll():
    return '''
        <h2>Vote for Your Favorite Option</h2>
        <form action="/vote" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Choose an option:<br>
            <input type="radio" name="option" value="A" required> Option A<br>
            <input type="radio" name="option" value="B"> Option B<br>
            <input type="radio" name="option" value="C"> Option C<br><br>
            <input type="submit" value="Submit Vote">
        </form>
    '''

@app.route('/vote', methods=['POST'])
def handle_vote():
    name = request.form.get('name')
    option = request.form.get('option')

    votes[name.lower()] = option.upper()
    return redirect(url_for('thank_voter', name=name))


@app.route('/thank-you/<name>')
def thank_voter(name):
    return f'''
        <h3>Thanks for voting, {name.title()}!</h3>
        <p><a href="/result">See Results</a> | <a href="/voter/{name}">Your Vote</a></p>
    '''

@app.route('/result')
def poll_result():
    option_filter = request.args.get('option')
    counts = {'A': 0, 'B': 0, 'C': 0}

    for vote in votes.values():
        if vote in counts:
            counts[vote] += 1

    if option_filter:
        option = option_filter.upper()
        count = counts.get(option, 0)
        return f"<h3>Total votes for Option {option}: {count}</h3>"


    return f"""
        <h3>Poll Results</h3>
        <ul>
            <li>Option A: {counts['A']} votes</li>
            <li>Option B: {counts['B']} votes</li>
            <li>Option C: {counts['C']} votes</li>
        </ul>
        <p>Filter by: ?option=A</p>
    """


@app.route('/voter/<name>')
def voter_vote(name):
    vote = votes.get(name.lower())
    if vote:
        return f"<p>{name.title()} voted for <b>Option {vote}</b>.</p>"
    else:
        return f"<p>No vote recorded for {name.title()}.</p>"

if __name__ == '__main__':
    app.run(debug=True)
