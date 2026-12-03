"""Flask application for the bind-mount practical."""
from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return {"message": "Hello from the Flask practical", "roll": 54}
