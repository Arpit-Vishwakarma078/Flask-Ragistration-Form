
from flask import Flask, render_template, request

# Create Flask application
app = Flask(__name__)

# Home page - Registration Form
@app.route('/')
def home():
    return render_template('index.html')


# Handle Registration Form Submission
@app.route('/register', methods=['POST'])
def register():

    name = request.form['name']
    city = request.form['city']
    phone = request.form['phone']

    return render_template(
        'success.html',
        name=name,
        city=city,
        phone=phone
    )


# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True)
