# importing flask 
from flask import *

# initializing the flask app
app = Flask(__name__)

# defining a simple route/endpoint
# dasignated endpoint from our web application function 
@app.route("/api/home")
# fuction for our web application
def home():
    return jsonify ({"Message": "Welcome to home api"})



# defining a simple route/endpoint
@app.route("/api/products")
# corresponding functions for our web application 
def products():
    return jsonify ({"Message" : "Welcome to the products api"})

# defining a simple route/endpoint
@app.route("/api/services")
# correspoding function for our web application
def service():
    return jsonify ({"message" : "welcome to service api"})

# run the app when this file is executed
app.run(debug=True)