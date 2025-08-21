from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Izinkan semua origin

# atau lebih spesifik
# CORS(app, origins=["http://shop-fe.test"])
