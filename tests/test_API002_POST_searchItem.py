import requests
"""
TC2: Search for a Product (Happy Path POST)

Action: Send a POST request to /api/searchProduct with a 
search parameter (e.g., search_product: top).

Verification: Assert that the status code is 200 and
 the JSON response body contains products that match the search term.
"""

def test_API002_Post_searchItem():

    url = "https://automationexercise.com/api/searchProduct"
    payload = {'search_product': 'top'}

    response = requests.post(url, data=payload)
    response.raise_for_status()

    # convert response into Python Dictionary
    response_data_json = response.json()

    # get the list of products from the dictionary
    product_list = response_data_json['products']

    asdf = [x['name'] for x in product_list]

    assert response.status_code == 200, f"status is not 200. it is = {response.status_code}"
    assert "Summer White Top" in asdf, f" summer white top is not in the product list"







