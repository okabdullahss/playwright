import requests


def test_API004_POST_createUser():

    url = "https://automationexercise.com/api/createAccount"
    payload = {"email":"selamemmoglu@protonmail.com",
               "password":"qweqweasdasd123",
               "firstname":"SALAKOGLAN",
               "lastname":"SOYAD",
               "name":"NAME",
               "address1":"",
               "country":"",
               "state":"",
               "zipcode":"",
               "city":"",
               "mobile_number":""}

    response = requests.post(url, data=payload)

    assert response.status_code == 200, f"stat code FAILURE = {response.status_code}"
    assert response.json()['message'] == "User created!", f"response message FAILURE = {response.json()['message']}"