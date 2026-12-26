import os
from pymongo import MongoClient
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

username = os.getenv("MONGO_USERNAME")
password = os.getenv("MONGO_PASSWORD")
cluster = os.getenv("MONGO_CLUSTER")

encoded_password = quote_plus(password)

MONGO_URI = (
    f"mongodb+srv://{username}:{encoded_password}@{cluster}/"
)

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

database = client["ecommerce_products"]

products_collection = database["products"]