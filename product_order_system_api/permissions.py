import requests


class ApiClient:
    def __init__(self, token_url, token_refresh_url, categories_url, products_url, addresses_url, orders_url, order_items_url, reviews_url):
        self.token__url = token_url
        self.token__refresh_url = token_refresh_url
        self.categories__url = categories_url
        self.products__url = products_url
        self.addresses__url = addresses_url
        self.orders__url = orders_url
        self.order__items__url = order_items_url
        self.reviews__url = reviews_url
        self.Categories = self.Categories_(self)


    def get_token(self, username, password):
        _data = {
            'username' : username,
            'password' : password,
        }
        login_to_api = requests.post(self.token__url, json = _data)
        access_token = login_to_api.json()['access']
        refresh__token = login_to_api.json()['refresh']
        headers = {
            'Content-Type' : 'application/json',
            'Authorization': 'Bearer ' + access_token
        }
        return headers, refresh_token

    class Categories_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            # self.username = username
            # self.password = password

        def get_categories(self):
            header, refresh_token = self.outer.get_token()
            categories = requests.get(self.outer.categories___url, headers=header)
            categories_dict = categories.json()
            print(categories.status_code)
            return categories_dict


if __name__ == '__main__':
    token_url = 'http://127.0.0.1:8000/pos/api/token/'
    token_refresh_url = 'http://127.0.0.1:8000/pos/api/token/refresh/'
    categories_url = 'http://127.0.0.1:8000/pos/api/categories/'
    products_url = 'http://127.0.0.1:8000/pos/api/products/'
    addresses_url = 'http://127.0.0.1:8000/pos/api/addresses/'
    orders_url = 'http://127.0.0.1:8000/pos/api/orders/'
    order_items_url = 'http://127.0.0.1:8000/pos/api/order-items/'
    reviews_url = 'http://127.0.0.1:8000/pos/api/reviews/'

    client = ApiClient(token_url, token_refresh_url, categories_url, products_url, addresses_url, orders_url, order_items_url, reviews_url)

    header, refresh_token = client.get_token('admin', 'admin')
    print(f'Api Headr: {header}')


    print('First Category Name Is: ')
    client.Categories.get_categories()