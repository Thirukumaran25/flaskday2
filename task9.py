from flask import Flask, request, redirect, url_for

app = Flask(__name__)


warranty_db = {
    'ABC123': '2 years',
    'XYZ789': '1 year',
    'DEF456': '3 years'
}

product_warranty = {
    'laptop': '2 years',
    'phone': '1 year',
    'headphones': '6 months',
    'monitor': '3 years'
}



@app.route('/check-warranty', methods=['GET'])
def check_warranty_form():
    return '''
        <h2>Check Product Warranty</h2>
        <form action="/check-warranty" method="POST">
            Enter Serial Number: <input type="text" name="serial" required><br><br>
            <input type="submit" value="Check Warranty">
        </form>
    '''



@app.route('/check-warranty', methods=['POST'])
def handle_warranty_check():
    serial = request.form.get('serial')
    return redirect(url_for('warranty_result', serial=serial))



@app.route('/result')
def warranty_result():
    serial = request.args.get('serial', '').upper()
    warranty = warranty_db.get(serial)

    if warranty:
        return f"<h3>Product Serial: {serial}</h3><p>Warranty: {warranty}</p>"
    else:
        return f"<h3>Product Serial: {serial}</h3><p>No warranty information found.</p>"



@app.route('/warranty/<product>')
def product_warranty_info(product):
    warranty = product_warranty.get(product.lower())
    if warranty:
        return f"<h3>{product.title()}</h3><p>Standard Warranty: {warranty}</p>"
    else:
        return f"<p>No warranty info found for product: {product}</p>", 404


if __name__ == '__main__':
    app.run(debug=True)
