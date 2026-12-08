# Test: Create Booking
# Request type: POST
# Request body: static (data is written directly inside code, not from json file)
# Note: In playwright.config.ts file, we add baseURL like this:
# baseURL: 'https://restful-booker.herokuapp.com'
import faker
from playwright.sync_api import sync_playwright
from faker import Faker
from utillities.random_data_util import RandomDataUtil
from datetime import datetime, timedelta


# Test function - Playwright will give us playwright object automatically
def test_create_booking():
    randomData = RandomDataUtil()
    # Base URL - Main website address
    base_url = "https://restful-booker.herokuapp.com"

    # Create a new API request context (like opening Postman)
    with sync_playwright() as pr:
        request_context = pr.request.new_context()

        first_name = randomData.get_first_name()
        last_name = randomData.get_last_name()
        total_price = randomData.get_random_number()
        deposit_paid = randomData.get_random_boolean()
        checkin_date = datetime.now().strftime("%Y-%m-%d")
        checkout_date = (datetime.now() + timedelta(days=5)).strftime("%Y-%m-%d")
        additional_needs = randomData.get_random_alphanumeric(6)

        # Request Body - Static data, written directly here, not from json file
        request_body = {
            "firstname": first_name,
            "lastname": last_name,
            "totalprice": total_price,
            "depositpaid": deposit_paid,
            "bookingdates": {
            "checkin": checkin_date,
            "checkout": checkout_date
            },
            "additionalneeds": additional_needs
        }

     # Send POST request to create booking with above body
     # Save server answer in 'response' variable
        response = request_context.post(url=f"{base_url}/booking", data=request_body)

    # Validations - Check request is successful or not
        assert response.ok
    # Check - Status code 200 = Success
        assert response.status == 200

         # Convert server response to Python dictionary
        response_body = response.json()
        # Print response to see in console
        print("Response body====>", response_body)

    # Field / Attribute validations - Check response has these keys or not
        assert "bookingid" in response_body
        assert "booking" in response_body

    # Data validation - Take booking details from response
        booking = response_body["booking"]

    # Verify - Server saved same data what we sent
        assert booking["firstname"] == first_name
        assert booking["lastname"] == last_name
        assert booking["totalprice"] == total_price
        assert booking["depositpaid"] == deposit_paid
        assert booking["additionalneeds"] == additional_needs

    # Nested json data validation - Check inside bookingdates
        assert booking["bookingdates"]["checkin"] == checkin_date
        assert booking["bookingdates"]["checkout"] == checkout_date

        # Close the API context - Like closing Postman after test
        request_context.dispose()
