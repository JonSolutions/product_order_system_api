import string
import sys
from datetime import datetime

import requests
import logging
import os

from sqlparse import formatter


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
        self.Products = self.Products_(self)
        self.Addresses = self.Addresses_(self)
        self.Orders = self.Orders_(self)
        self.Order_items = self.OrderItems_(self)
        self.Reviews = self.Reviews_(self)

    def myLogger(self):
        current_dir = os.getcwd()
        if not os.path.join(current_dir, 'logs/'):
            os.makedirs(os.path.join(current_dir, 'logs/'))
        folder_name = 'logs'
        file_name = 'api_client.log'
        log_file_path = os.path.join(current_dir, folder_name, file_name)
        if not os.path.exists(log_file_path):
            folder_path = os.path.join(current_dir, folder_name)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
            with open(log_file_path, 'a') as log_file:
                pass


        logger = logging.getLogger(__name__)
        if not logger.handlers:
            file_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s - %(threadName)s - %(lineno)d - %(pathname)s')
            filehandler = logging.FileHandler(log_file_path)
            filehandler.setFormatter(file_format)
            logger_level = logging.INFO
            logger.setLevel(logger_level)
            logger.addHandler(filehandler)
        return logger


    def get_token(self, username, password):
        data = {
            'username' : username,
            'password' : password,
        }
        login_to_api = requests.post(self.token__url, json=data)
        access_token = login_to_api.json()['access']
        refresh_token = login_to_api.json()['refresh']
        headers = {
            'Content-Type' : 'application/json',
            'Authorization': 'Bearer ' + access_token
        }
        return headers, refresh_token

    class Categories_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            self.logger = self.outer.myLogger()



        def get_categories(self, username, password):
            header, refresh_token = self.outer.get_token(username, password)
            categories = requests.get(self.outer.categories__url, headers=header)
            categories_dict = categories.json()

            self.logger.info(f' Reason :{categories.reason} - Text: {categories.text} --> Categories List Status Code: {categories.status_code}')
            return categories_dict

        def create_category(self, username, password, category__data):
            header, refresh_token = self.outer.get_token(username, password)
            try:
                create_category = requests.post(self.outer.categories__url, json = category__data, headers=header)
            except Exception as e:
                self.logger.error(f' Create Category Error: {e}')
            finally:
                self.logger.info(f' Reason :{create_category.reason} - Text: {create_category.text} --> Category Creation Status Code: {create_category.status_code}')


        def update_category(self, username, password, category__data, category_id):
            header, refresh_token = self.outer.get_token(username, password)
            update_category = requests.put(self.outer.categories__url + f'{category_id}/', json = category__data, headers=header)

            self.logger.info(f' Reason: {update_category.reason} - Text: {update_category.text} --> Category Update Status Code: {update_category.status_code}')


        def delete_category(self, username, password, category_id):
            header, refresh_token = self.outer.get_token(username, password)
            delete_category = requests.delete(self.outer.categories__url + f'{category_id}/', headers=header)

            self.logger.info(f' Reason: {delete_category.reason} - Text: {delete_category.text} --> Category Delete Status Code: {delete_category.status_code}')


    class Products_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            self.logger = self.outer.myLogger()

        def get_products(self, username, password):
            header, refresh_token = self.outer.get_token(username, password)
            products = requests.get(self.outer.products__url, headers=header)
            product_dict = products.json()

            self.logger.info(f' Reason :{products.reason} - Text: {products.text} --> Products Fetchion Status Code: {products.status_code}')
            return product_dict

        def create_product(self, username, password, product_data):
            header, refresh_token = self.outer.get_token(username, password)
            create_product = requests.post(self.outer.categories__url, json = product_data, headers=header)

            self.logger.info(f' Reason :{create_product.reason} - Text: {create_product.text} --> Product Creation Status Code: {create_product.status_code}')

        def update_product(self, username, password, product_data, product_id):
            header, refresh_token = self.outer.get_token(username, password)
            update_product = requests.put(self.outer.categories__url + f'{product_id}/', json = product_data, headers=header)

            self.logger.info(f' Reason :{update_product.reason} - Text: {update_product.text} --> Product Update Status Code: {update_product.status_code}')

        def delete_product(self, username, password, product_id):
            header, refresh_token = self.outer.get_token(username, password)
            delete_product = requests.delete(self.outer.categories__url + f'{product_id}/', headers=header)

            self.logger.info(f' Reason :{delete_product.reason} - Text: {delete_product.text} --> Product Deletion Status Code: {delete_product.status_code}')



    class Addresses_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            self.logger = self.outer.myLogger()

        def get_addresses(self, username, password):
            header, refresh_token = self.outer.get_token(username, password)
            addresses = requests.get(self.outer.addresses__url, headers=header)
            addresses_dict = addresses.json()

            self.logger.info(f' Reason :{addresses.reason} - Text: {addresses.text} --> Addresses Fetch Status Code: {addresses.status_code}')
            return addresses_dict

        def create_address(self, username, password, address_data):
            header, refresh_token = self.outer.get_token(username, password)
            create_address = requests.post(self.outer.categories__url, json = address_data, headers=header)

            self.logger.info(f' Reason :{create_address.reason} - Text: {create_address.text} --> Address Creation Status Code: {create_address.status_code}')


        def update_address(self, username, password, address_data, address_id):
            header, refresh_token = self.outer.get_token(username, password)
            update_address = requests.put(self.outer.categories__url + f'{address_id}/', json = address_data, headers=header)

            self.logger.info(f' Reason :{update_address.reason} - Text: {update_address.text} --> Address Update Status Code: {update_address.status_code}')

        def delete_address(self, username, password, address_id):
            header, refresh_token = self.outer.get_token(username, password)
            delete_address = requests.delete(self.outer.categories__url + f'{address_id}/', headers=header)

            self.logger.info(f' Reason :{delete_address.reason} - Text: {delete_address.text} --> Address Deletion Status Code: {delete_address.status_code}')




    class Orders_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            self.logger = self.outer.myLogger()


        def get_orders(self, username, password):
            header, refresh_token = self.outer.get_token(username, password)
            orders = requests.get(self.outer.orders__url, headers=header)
            orders_dict = orders.json()

            self.logger.info(f' Reason :{orders.reason} - Text: {orders.text} --> Orders Fetch Status Code: {orders.status_code}')
            return orders_dict

        def create_order(self, username, password, order_data):
            header, refresh_token = self.outer.get_token(username, password)
            create_order = requests.post(self.outer.categories__url, json = order_data, headers=header)

            self.logger.info(f' Reason :{create_order.reason} - Text: {create_order.text} --> Order Creation Status Code: {create_order.status_code}')
            return


        def update_order(self, username, password, order_data, order_id):
            header, refresh_token = self.outer.get_token(username, password)
            update_order = requests.put(self.outer.categories__url + f'{order_id}/', json = order_data, headers=header)

            self.logger.info(f' Reason :{update_order.reason} - Text: {update_order.text} --> Order Update Status Code: {update_order.status_code}')
            return


        def delete_order(self, username, password, order_id):
            header, refresh_token = self.outer.get_token(username, password)
            delete_order = requests.delete(self.outer.categories__url + f'{order_id}/', headers=header)

            self.logger.info(f' Reason :{delete_order.reason} - Text: {delete_order.text} --> Order Delete Status Code: {delete_order.status_code}')
            return



    class OrderItems_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            self.logger = self.outer.myLogger()

        def get_order_items(self, username, password):
            header, refresh_token = self.outer.get_token(username, password)
            order_items = requests.get(self.outer.order__items__url, headers=header)
            order_items_dict = order_items.json()
            self.logger.info(f' Reason :{order_items.reason} - Text: {order_items.text} --> OrderItems Fetch Status Code: {order_items.status_code}')
            return order_items_dict

        def create_order_item(self, username, password, order_item_data):
            header, refresh_token = self.outer.get_token(username, password)
            create_order_item = requests.post(self.outer.categories__url, json = order_item_data, headers=header)

            self.logger.info(f' Reason :{create_order_item.reason} - Text: {create_order_item.text} --> OrderItem Creation Status Code: {create_order_item.status_code}')


        def update_order_item(self, username, password, order_item_data, order_item_id):
            header, refresh_token = self.outer.get_token(username, password)
            update_order_item = requests.put(self.outer.categories__url + f'{order_item_id}/', json = order_item_data, headers=header)

            self.logger.info(f' Reason :{update_order_item.reason} - Text: {update_order_item.text} --> OrderItem Update Status Code: {update_order_item.status_code}')


        def delete_order_item(self, username, password, order_item_id):
            header, refresh_token = self.outer.get_token(username, password)
            delete_order_item = requests.delete(self.outer.categories__url + f'{order_item_id}/', headers=header)

            self.logger.info(f' Reason :{delete_order_item.reason} - Text: {delete_order_item.text} --> OrderItem Deletion Status Code: {delete_order_item.status_code}')



    class Reviews_:
        def __init__(self, outer_instance):
            self.outer = outer_instance
            self.logger = self.outer.myLogger()

        def get_reviews(self, username, password):
            header, refresh_token = self.outer.get_token(username, password)
            reviews = requests.get(self.outer.reviews__url, headers=header)
            reviews_dict = reviews.json()

            self.logger.info(f' Reason :{reviews.reason} - Text: {reviews.text} --> Reviews Fetched Status Code: {reviews.status_code}')
            return reviews_dict

        def create_review(self, username, password, review_data):
            header, refresh_token = self.outer.get_token(username, password)
            create_review = requests.post(self.outer.categories__url, json = review_data, headers=header)

            self.logger.info(f' Reason :{create_review.reason} - Text: {create_review.text} --> Review Create Status Code: {create_review.status_code}')


        def update_review(self, username, password, review_data, review_id):
            header, refresh_token = self.outer.get_token(username, password)
            update_review = requests.put(self.outer.categories__url + f'{review_id}/', json = review_data, headers=header)

            self.logger.info(f' Reason :{update_review.reason} - Text: {update_review.text} --> Review Update Status Code: {update_review.status_code}')


        def delete_review(self, username, password, review_id):
            header, refresh_token = self.outer.get_token(username, password)
            delete_review = requests.delete(self.outer.categories__url + f'{review_id}/', headers=header)

            self.logger.info(f' Reason :{delete_review.reason} - Text: {delete_review.text} --> Review Deletion Status Code: {delete_review.status_code}')




if __name__ == '__main__':
    _token_url = 'http://127.0.0.1:8000/pos/api/token/'
    _token_refresh_url = 'http://127.0.0.1:8000/pos/api/token/refresh/'
    _categories_url = 'http://127.0.0.1:8000/pos/api/categories/'
    _products_url = 'http://127.0.0.1:8000/pos/api/products/'
    _addresses_url = 'http://127.0.0.1:8000/pos/api/addresses/'
    _orders_url = 'http://127.0.0.1:8000/pos/api/orders/'
    _order_items_url = 'http://127.0.0.1:8000/pos/api/order-items/'
    _reviews_url = 'http://127.0.0.1:8000/pos/api/reviews/'

    import random
    letter = random.choice(string.ascii_lowercase)
    number = random.randint(1, 20)
    _category_data =     {
        "name": f"enndi{letter}e",
        "description": "my descnription",
        "is_active": True
    }
    _product_data = {
        'category': 3,
        'name': f'hisense{letter}55inch',
        'sku': 'WWERTTREERTYUYTRERT',
        'description': 'perfect description',
        'price': f'{5}{number}{000.87}',
        'image': 'my_image',
        'available_quantity': f'{number}{100}',
        'tags': {
        'name' : f'namj{letter}je',
        'description': 'description',
        'is_active': 'is_active',
    },
    }
    _address_data = {
        'user': 1,
        'address_line1': f'faddress1{letter}n',
        'address_line2': f'address{letter}m',
        'city': 'Nairobi',
        'state': 'Nairobi',
        'postal_code': f'my postal {letter}ode',
        'country': f'Keny{letter}',
        'is_default': False,
    }
    _order_data = {
        'user': number,
        'order_number': f'{8765}{number}{43}',
        'address': number,
        'status': 'pending',
        'total_price': 8905.08,
        'placed_at': datetime.now,
    }
    _order_item_data = {
        'order': number,
        'product': number,
        'quantity': 2,
        'price_at_order': 100.5,
    }
    _review_data = {
        'user': number,
        'product': number,
        'rating': 2,
        'comment': 'my comment',
    }

    client = ApiClient(_token_url, _token_refresh_url, _categories_url, _products_url, _addresses_url, _orders_url, _order_items_url, _reviews_url)

    client.Categories.get_categories('admin','admin')
    client.Categories.create_category('admin', 'admin', _category_data)
    # client.Categories.update_category('admin', 'admin', _category_data, 4)
    # client.Categories.delete_category('admin', 'admin', 1)

    # client.Products.get_products('admin','admin')
    # client.Products.create_product('admin', 'admin', _product_data)
    # client.Products.update_product('admin', 'admin', _product_data, 1)
    # # client.Products.delete_category('admin', 'admin', 1)
    #
    # client.Addresses.get_addresses('admin','admin')
    # client.Addresses.create_address('admin', 'admin', _category_data)
    # client.Addresses.update_address('admin', 'admin', _category_data, 1)
    # # client.Address.delete_address('admin', 'admin', 1)
    #
    # client.Orders.get_orders('admin','admin')
    # client.Orders.create_order('admin', 'admin', _order_data)
    # client.Orders.update_order('admin', 'admin', _order_data, 1)
    # # client.Orders.delete_category('admin', 'admin', 1)
    #
    # client.Order_items.get_order_items('admin','admin')
    # client.Order_items.create_order_item('admin', 'admin', _order_item_data)
    # client.Order_items.update_order_item('admin', 'admin', _order_item_data, 1)
    # # client.Order_items.delete_order_item('admin', 'admin', 1)
    #
