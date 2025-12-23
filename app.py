# app.py file
import os

from bson import ObjectId

import database as db

from dotenv import load_dotenv
from flask import Flask, request, jsonify
from flask_login import LoginManager
from app.models.users.user import find_by_id

# Set up flask, then load the dotenv file, and get variables from it
app = Flask(__name__)

dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

users = db.users
accounts = db.accounts
transactions = db.transactions

# set up logins
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@app.route('/')
def index():
    data = list(users.find({}, {'_id': False}))
    return jsonify(data)

@login_manager.user_loader
def load_user(user_id):
    return find_by_id(user_id)

if __name__ == '__main__':
    app.run(debug=True)