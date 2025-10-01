import requests
"""TC3: Verify Login with Valid Credentials (Auth Happy Path)

Action: Send a POST request to /api/verifyLogin with a valid email and password.

Verification: Assert that the status code is 200 and the 
response message is "User exists!".
"""

def test_valid_credentials():

    url = "https://automationexercise.com/api/verifyLogin"

    payload = {"email":"selamemmoglu@protonmail.com",
               "password":"qweqweasdasd123"}

    response = requests.post(url,data=payload)

    #check for failed request
    response.raise_for_status()

    assert response.status_code == 200, f"status code is not 200. It is {response.status_code}"
    assert response.json()['message'] == "User exists!", f"response message failure!!  = {response.json()['message']}"
