import requests
import json

id = input('Enter record id ::')

response = requests.get(('https://api.restful-api.dev/objects/{}').format(id))

# print(response.status_code)
# print(response.headers)

if response.status_code != 200:
    print('Error in response')
else:
    response_json = response.json()
    product_id = response_json['id']
    product_name = response_json['name']
    produce_price = ''
    if response_json['producePrice']:
        produce_price = response_json['producePrice']
    else:
        produce_price = 'price not available'
    print('product_id :: {} | product_name :: {} | produce_price :: {}'.format(product_id, product_name, produce_price))
