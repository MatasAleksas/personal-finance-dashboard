# user.py model
import datetime

from werkzeug.security import generate_password_hash
from flask_login import UserMixin
from database import db
from bson import ObjectId

class User(UserMixin):

    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.email = user_data['email']
        self.name = user_data['name']
        self.created_at = user_data['created_at']

    def get_id(self):
        return self.id


# helper functions

def create_user(email, name, password):
    if db.users.find_one({'email': email}):
        print('user already exists')
        return False

    hashed_pass = generate_password_hash(password)

    user = {
        'email': email,
        'name': name,
        'password': hashed_pass,
        'created_at': datetime.datetime.now()
    }

    db.users.insert_one(user)
    user_obj = User(user)

    return user_obj

def find_by_id(user_id):
    user_object_id = ObjectId(user_id)

    user = db.users.find_one({'_id': user_object_id})

    if user:
        return User(user)
    else:
        return None

def find_by_email(email):
    user = db.users.find_one({'email': email})

    if user:
        return User(user)
    else:
        return None

