# database.py - used for separation of concerns when dealing with the database

import os
import sys

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path)

MONGO_URI = os.getenv('URI_STRING')
DB_NAME = os.getenv('DB_NAME')

try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    db = client[DB_NAME]

    ping_status = client.admin.command('ping')

    print(f"Ping success: {ping_status}")
    print("Connected to MongoDB")

    users = db['users']
    accounts = db['accounts']
    transactions = db['transactions']

except ConnectionFailure as e:
    print(f"Connection failure: {e}")
    sys.exit(1)

except Exception as e:
    print(f"Exception: {e}")
    sys.exit(1)