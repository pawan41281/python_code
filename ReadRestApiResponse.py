import requests
import json

response = requests.get('https://api.restful-api.dev/objects')

# print(response.status_code)
# print(response.headers)

if response.status_code != 200:
    print('Error in response')
else:
    #print(response.json())

    response_json = response.json()

    # print(response_dict)
    # print(json.dumps(response_dict, indent=4, sort_keys=True))

    product_id = ''
    product_name = ''
    produce_price = ''

    for item in response_json:
        for key,value in item.items():
            #print('key::',key,' | value::',value)
            if key == 'id':
                product_id = value
            if key=='name':
                product_name=value
            if key == 'data' and value is not None:
                if value != 'price' in value:
                    produce_price=value['price']
                else:
                    produce_price = 'Price not available'

        print('product_id :: {} | product_name :: {} | produce_price :: {}'.format(product_id,product_name, produce_price))


