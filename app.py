from flask import Flask, request ,render_template,redirect,url_for


app=Flask(__name__)


@app.route('/')
def home():
    return 'This is home page'

@app.route('/user/<username>')
def user(username):
    return f'<h1>Hello {username}</h1>'

@app.route('/square/<int:number>')
def square(number):
    result = number **2
    return f'<h1>The square of {number} is {result}</h1>'


@app.route('/search')
def search():
    name=request.args.get('name','')
    return (f'seaching name {name}')


@app.route('/form', methods=['GET','POST'])
def form():
    return render_template('form.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        return 'You logged in'
    return 'Please Login'
    


@app.route('/form1')
def form1():
    return '''
    <h2>Submit Your Name</h2>
    <form action="/submit" method="POST">
        <input type="text" name="username" placeholder="Enter your name" required>
        <br><br>
        <button type="submit">Submit</button>
    </form>
    '''

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form['username']
    return f'<h1>Hello, {username}!</h1>'  


@app.route('/start')
def start():
    return redirect(url_for('form1'))


is_logged_in = False

@app.route('/dashboard')
def dashboard():
    if not is_logged_in:
        return redirect(url_for('login'))
    return '<h1>Welcome to your Dashboard!</h1>'



if __name__=='__main__':
    app.run(debug=True)
