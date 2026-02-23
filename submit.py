#  Create a form on the frontend that, when submitted, inserts data into MongoDB Atlas.
#   Upon successful submission, the user should be redirected to another page displaying the message "Data submitted successfully".
#    If there's an error during submission, display the error on the same page without redirection.

from flask import Flask
from pymongo import MongoClient

app = Flask(__name__)

@app.route("/submit", methods=["POST", "GET"])
def submit_data():
    if request.method == "POST"
        try:
            # Connect to MongoDB Atlas
            client = MongoClient("mongodb+srv://deeprasingh141:Bangalore141@cluster0.5j7kq.mongodb.net/")
            db = client.deeprasingh141
            collection = db.your_collection_name

        