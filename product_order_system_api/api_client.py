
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
    refresh_token = login_to_api.json()['refresh']
    headers = {
        'Content-Type' : 'application/json',
        'Authorization': 'Bearer ' + access_token
    }
    return headers, refresh_token

def get_categories():
    header, refresh_token = get_token()
    print(header)
    categories = requests.get(categoriesURL, headers=header)
    if categories.status_code != 200:
        all_categories = categories.json()
        print(all_categories)
    else:
        print(str(categories.status_code) + ' ' + categories.reason)

get_categories()

def get_products():
    header, refresh_token = get_token()
    print(header)
    print(f'Refresh Token: {refresh_token}')
    products = requests.get(productsURL, headers=header)
    if products.status_code != 200:
        all_products = products
        print(all_products)
    else:
        print(str(products.status_code) + '' + products.reason)

get_products()
