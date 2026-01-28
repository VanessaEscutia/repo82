from flask import Blueprint, jsonify

Blueprint_home = Blueprint('home', __name__)

@Blueprint_home.route('/')
def home():
    return jsonify({"message": "Welcome to the Flask APssI!"})