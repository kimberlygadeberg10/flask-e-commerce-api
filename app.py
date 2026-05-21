# Import Flask so we can create our API application
from flask import Flask

# Create the Flask app
app = Flask(__name__)

# Basic home route to make sure the server is working
@app.route("/")
def home():
    return {"message": "Welcome to the Flask E-commerce API"}

# Run the app only when this file is executed directly
if __name__ == "__main__":
    app.run(debug=True)