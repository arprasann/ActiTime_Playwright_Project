import pytest
import json
from playwright.sync_api import sync_playwright

# Base URL - Main website address for all API tests
base_url = "https://restful-booker.herokuapp.com"

# Global variables - To share booking_id and token between all tests
booking_id = None
token = None

# Utility Function - To read data from json file
def read_json(file_path):
    # Open the json file in read mode
    file = open(file_path, "r")
    # Convert json text to Python dictionary and return it
    return json.load(file)

# Fixture - Creates Playwright API client once for all tests
@pytest.fixture(scope="session")
def request_context():
    with sync_playwright() as gr:
        # Create a new API request context (like opening Postman)
        context = gr.request.new_context()
        # Give this context to all tests
        yield context
         # After all tests, close the context
        context.dispose()

# 1) Create Booking (POST) - Create new booking and get booking id
def test_create_booking(request_context):
    # Read booking data (firstname, lastname, price etc) from json file
    data = read_json("testdata/post_request_booking_data.json")
    # Send POST request to create booking
    response = request_context.post(url=f"{base_url}/booking", data=data)
    # Check - Request is successful or not
    assert response.ok, "POST request failed"
    # Check - Status code should be 200 = Success
    assert response.status == 200

    # Convert server response to Python dictionary
    response_body = response.json()
    # Print response to see in console
    print("Create Booking Response:", response_body)

    # Check - Response has bookingid and booking details
    assert "bookingid" in response_body
    assert "booking" in response_body

    # Take booking details from response
    booking = response_body["booking"]

    # Verify - Server saved same data what we sent
    assert booking["firstname"] == data["firstname"]
    assert booking["lastname"] == data["lastname"]
    assert booking["totalprice"] == data["totalprice"]
    assert booking["depositpaid"] == data["depositpaid"]
    assert booking["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert booking["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]

    # Save bookingid in global variable, so other tests can use same booking
    global booking_id
    booking_id = response_body["bookingid"]
    print("Post http method executed succssfully....")
    print()
    print()

# 2) Get Booking Details (GET) - Get booking by ID
def test_get_booking_by_id(request_context):
    # Read SAME data from testdata folder to compare with GET response
    data = read_json("testdata/post_request_booking_data.json")
    # Send GET request with booking_id to fetch details
    response = request_context.get(f"{base_url}/booking/{booking_id}")
    # Check - Request is successful
    assert response.ok
    # Check - Status code 200 = Found
    assert response.status == 200

    # Convert response to dictionary
    response_body = response.json()
    # Print response
    print(f"Booking details fetched by ID {booking_id}", response_body)
    # Check - Response has firstname and lastname
    assert "firstname" in response_body
    assert "lastname" in response_body

    # Verify - GET response matches data from testdata folder
    assert response_body["firstname"] == data["firstname"]
    assert response_body["lastname"] == data["lastname"]
    assert response_body["totalprice"] == data["totalprice"]
    assert response_body["depositpaid"] == data["depositpaid"]
    assert response_body["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert response_body["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]
    print("Get http method executed succssfully....")
    print()
    print()

# 3) Create Token (POST /auth) - Login to get token for Update/Delete
def test_create_token(request_context):
    # Read login data (username, password) from json file
    data = read_json("testdata/post_token_generation.json")
    # Send POST request to /auth to get token
    response = request_context.post(url=f"{base_url}/auth", data=data)
    # Check - Request successful
    assert response.ok
    # Check - Status 200 = Success
    assert response.status == 200

    # Convert response to dictionary
    response_body = response.json()
    # Print token response
    print("Token creation response: ", response_body)

    # Check - Response has token
    assert "token" in response_body
    # Save token in global variable, so Update/Delete can use it
    global token
    token = response_body["token"]
    # Check - Token is not empty, it is a real token
    assert len(token) > 3
    print("Token Generation post method executed succssfully....")
    print()
    print()

# Update Booking (PUT) - Update full booking using token
def test_update_booking(request_context):
    # Read new updated data from json file
    data = read_json("testdata/put_request_booking_data.json")
    # Send PUT request with booking_id + token in Cookie header
    # Cookie = Permission slip, without token server will not allow update
    response = request_context.put(url=f"{base_url}/booking/{booking_id}",
                                     data=data,
                                     headers={"Cookie": f"token={token}"})
    # Check - Request successful
    assert response.ok
    # Check - Status 200 = Updated
    assert response.status == 200

    # Convert response to dictionary
    response_body = response.json()
    # Print response - f-string is used to show real booking_id
    print(f"Update response for booking id {booking_id}", response_body)

    # Verify - Server updated to new data or not
    assert response_body["firstname"] == data["firstname"]
    assert response_body["totalprice"] == data["totalprice"]
    assert response_body["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert response_body["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]
    assert response_body["additionalneeds"] == data["additionalneeds"]
    print("Update Put http method executed succssfully....")
    print()
    print()

#Delete Booking (DELETE) - Delete booking using token
def test_delete_booking(request_context):
    # Send DELETE request with booking_id + token in Cookie header
    response = request_context.delete(url=f"{base_url}/booking/{booking_id}",
                                    headers={"Cookie": f"token={token}"})
    # Check - Delete success status is 201 for this API
    assert response.status == 201
    # Print confirmation message
    print("Booking deleted succesfully-->ID", booking_id)

# 6) Get Booking Details (GET) - Get booking by ID
def test_get_booking_by_id_after_delete(request_context):
    # Send GET request with booking_id to fetch details
    response = request_context.get(f"{base_url}/booking/{booking_id}")
    # Check - Request is successful
    assert "Not Found" in response.text()

    # Check - Status code 404 = Found
    assert response.status == 404

    print("Get http method executed succssfully....")
    print()
    print()