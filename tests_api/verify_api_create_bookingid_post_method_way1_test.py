# Test: Create Booking
# Request type: POST
# Request body: static (data is written directly inside code, not from json file)
# Note: In playwright.config.ts file, we add baseURL like this:
# baseURL: 'https://restful-booker.herokuapp.com'

from playwright.sync_api import sync_playwright

# Test function - Playwright will give us playwright object automatically
def test_create_booking():
    # Base URL - Main website address
    base_url = "https://restful-booker.herokuapp.com"

    # Create a new API request context (like opening Postman)
    with sync_playwright() as pr:
        request_context = pr.request.new_context()

        # Request Body - Static data, written directly here, not from json file
        request_body = {
            "firstname": "Jim1",
            "lastname": "Brown1",
            "totalprice": 2000,
            "depositpaid": False,
            "bookingdates": {
            "checkin": "2025-07-01",
            "checkout": "2025-07-05"
            },
            "additionalneeds": "super bowls"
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
        assert booking["firstname"] == "Jim1"
        assert booking["lastname"] == "Brown1"
        assert booking["totalprice"] == 2000
        assert booking["depositpaid"] is False
        assert booking["additionalneeds"] == "super bowls"

    # Nested json data validation - Check inside bookingdates
        assert booking["bookingdates"]["checkin"] == "2025-07-01"
        assert booking["bookingdates"]["checkout"] == "2025-07-05"

        # Close the API context - Like closing Postman after test
        request_context.dispose()
