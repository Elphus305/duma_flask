# import flask
from flask import *
# importing pymysql
import pymysql
# importing dictcursors
import pymysql.cursors

# initialize the flask app
app = Flask(__name__)
import os 
app.config['UPLOAD_FOLDER'] = 'static/images'
# define the route for the corresponding web application program
@app.route("/api/signup", methods = ['POST'])
# function corresponding to the route    
def signup():
    # getting user input
    username = request.form['username']
    password = request.form['password']
    email = request.form['email']
    phone = request.form['phone']
    # establishing a connection to our database 
    connection = pymysql.connect (user = 'root', host= 'localhost', password = '', database = 'dumasokogarden')
    # defining the cursor 
    cursor = connection.cursor()
    # sql query to  insert data into the database
    sql = "insert into users(username, password, email, phone) values (%s, %s, %s, %s)"
    # defining the data to replace the placeholders 
    data = (username, password, email, phone) 
    # execute the sql query
    cursor.execute(sql, data)
    # commiting changes to the database
    connection.commit()
    return jsonify ({'success' : 'Thankyou for signing up'})

# defining the route for the corresponding web application program
@app.route("/api/signin", methods = ['POST'] )
# function corresponding to the route
def sighnin():
    # getting user input
    email = request.form['email']
    password = request.form['password']
    # establishing connection to the database
    connection = pymysql.connect (user = 'root', host = 'localhost', password = '', database = 'dumasokogarden')
    # defining the cursor
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    # creating the sql query toselect user info
    sql = "select * from users where email = %s and password = %s"
    # define /preparing the data
    data = (email, password)
    # execute the sqlcquery
    cursor.execute(sql, data)
    # checking number of rows returned after query execution 
    count = cursor.rowcount
    # if the condition to check for zero rows return 
    if count == 0:
         return jsonify({"message": "login failed"})
    # cursor fetches one row normally the first row
    else:
        user = cursor.fetchone()
        return jsonify({"message" : "sighnin succesful", "user": user}) 
    
    

# add_product api
# creating a route 
@app.route("/api/add_product", methods = ['post'])
# defining the corresponing web application function
def add_product():
    # get user inputs
    product_name = request.form['product_name']
    product_description = request.form['product_description']
    product_cost = request.form['product_cost']
    # extracting the image data
    photo = request.files['product_photo']
    # extracting the image filename
    filename = photo.filename
    # defining the photos the file has 
    photo_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    # saving the file path
    photo.save(photo_path)



    # establishing a connection to the database
    connection = pymysql.connect(user = 'root', host = 'localhost', password = '', database = 'dumasokogarden')  
    # define the cursor
    cursor = connection.cursor()
    # define the sql query
    sql = "insert into product_details(product_name, product_description, product_cost, product_photo) values (%s, %s, %s, %s)"
    # prepare/define the data
    data = (product_name, product_description, product_cost, filename)
    # execute the sql query
    cursor.execute(sql, data)
    # sava/commit the changes to the database
    connection.commit()
    # return a response to the user
    return jsonify ({"Message" : "Products details added successsfully"})





# get_product_details_api
# defining the route
@app.route("/api/get_product_details")
# define the corresponding web application function 
def get_product_details():
    # establishing a connection to the database
    connection = pymysql.connect(user = 'root', host = 'localhost', password = '', database = 'dumasokogarden')
    # defining the cursor
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    # defining the sql query
    sql = "select * from product_details"
    # execute the sql query
    cursor.execute(sql)
    # fetching all rows retrieved by the sql query
    product_details = cursor.fetchall()
    # closing the database connection 
    connection.close()
    # return a response to the user 
    return jsonify(product_details)





# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth

@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"

        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))

        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']

        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')

        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": "1",  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
             "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }

        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }

        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL

        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"}) 
    






# run then app
app.run(debug = True) 