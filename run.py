from app import create_app
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allows all origins
# OR, more secure:
# CORS(app, origins=["http://localhost:3000"])
