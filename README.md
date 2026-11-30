# Flask Ragistration Form
A beginner-friendly Flask web application that collects a user's name, city, and phone number, then displays the submitted details on a confirmation page.
Features
Displays a registration form in the browser.
Accepts name, city, and phone number.
Sends form data to a Flask route using the HTTP `POST` method.
Displays submitted details on a confirmation page.
Uses HTML templates with Flask.
Does not use a database; submitted details are displayed for the current request only.
Technologies
Python
Flask
HTML
CSS
Project Structure
```text
FlaskForm-Arpit/
├── app.py
└── templates/
    ├── index.html
    └── success.html
```
Requirements
Python installed
Flask
Installation
Open a terminal in the project folder and install Flask:
```bash
python -m pip install flask
```
Run the Application
```bash
python app.py
```
Open this address in your browser:
```text
http://127.0.0.1:5000/
```
Fill in the name, city, and phone number, then click Register. The confirmation page displays the submitted details.
How It Works
The browser requests `/`.
Flask renders `templates/index.html`.
The user fills in the form and submits it.
The form sends a `POST` request to `/register`.
Flask reads the values using `request.form`.
Flask renders `templates/success.html` with the submitted values.
Notes
Run the application locally for this assignment.
This project does not permanently store registrations.
`debug=True` is suitable for local development only, not production deployment.
