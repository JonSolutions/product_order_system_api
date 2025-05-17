
import requests

productsURL = 'http://127.0.0.1:8000/pos/api/products/'
tokenURL = 'http://127.0.0.1:8000/pos/api/token/'
categoriesURL = 'http://127.0.0.1:8000/pos/api/categories/'
token_refreshURL = 'http://127.0.0.1:8000/pos/api/token/refresh/'


def get_token():
    data = {
        'username' : 'josef',
        'password' : 'josef',
    }
    login_to_api = requests.post(tokenURL, json=data)
    access_token = login_to_api.json()['access']
    headers = {
        'Content-Type' : 'application/json',
        'Authorization': 'Bearer ' + access_token
    }
    return headers

def get_categories():
    header = get_token()
    print(header)
    categories = requests.get(categoriesURL, headers=header)
    all_categories = categories.json()

get_categories()

def get_products():
    header = get_token()
    print(header)
    products = requests.get(productsURL, headers=header)
    all_products = products.json()
    print(all_products)

get_products()
