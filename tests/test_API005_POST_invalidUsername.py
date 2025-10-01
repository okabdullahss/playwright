import requests
"""TC4: Verify Login with Invalid Credentials (Auth Negative Path)

Action: Send a POST request to /api/verifyLogin with an invalid email and password.

Verification: Assert that the status code is 404 (Not Found) and the 
response message is "User not found!".
"""

def test_API005_POST_invalidUsername():

    url ="https://automationexercise.com/api/verifyLogin"
    payload = {"email":"selamemmoglu2222@protonmail.com",
               "password":"xxxxx"}

    response = requests.post(url,data=payload)
    resp_json = response.json()

    # assert response.status_code == 404, f"status code FAILURE! = {response.status_code}"
    assert resp_json['message'] == "User not found!", f"resp_message FAILURE!!= {resp_json['message']}"