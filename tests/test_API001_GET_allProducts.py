import requests

"""
TC1: Get All Products List (Happy Path GET)

Action: Send a GET request to /api/productsList.

Verification: Assert that the HTTP status code is 200 (OK)
 and the JSON response body contains a key named products.
"""


def test_API01_GET_allProducts():
    url = "https://automationexercise.com/api/productsList"
    response = requests.get(url)

    status_code = response.status_code
    response_data = response.json()

    assert status_code == 200, f"stat code is not 200. it is {status_code}"
    assert len(response_data['products']) > 0, f"the product number is 0. empty products list"

