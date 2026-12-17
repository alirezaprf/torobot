import os
from pymongo import MongoClient

# A separate local database for the demo. No live seller connections.
client = MongoClient(os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017"),
                     serverSelectionTimeoutMS=4000, connect=False)


def get_collection(name):
    return client["torobot_demo"][name]


def create_unique_index(collection, fields):
    collection.create_index([(key, 1) for key in fields], unique=True)
