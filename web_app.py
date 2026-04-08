"""
Congressional Trade Disclosure Analysis Tool - Assignment 7

Minimal Flask application that serves a simple response at the root URL.
"""

from flask import Flask

# Create Flask app instance
app = Flask(__name__)


# Define route for root URL
@app.route("/")
def home():
    return """
    <h1>Congressional Trade Disclosure Analysis Tool</h1>
    <p>Welcome to the web application prototype.</p>
    <p>Assignment 7: Flask server is running successfully.</p>
    """


# Run the development server
if __name__ == "__main__":
    app.run(debug=True)