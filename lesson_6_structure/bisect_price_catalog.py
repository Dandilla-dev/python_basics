from bisect import bisect_left, bisect_right

products = [
    {"name": "desk lamp", "price": 45},
    {"name": "pen", "price": 2},
    {"name": "notebook", "price": 5},
    {"name": "water bottle", "price": 12},
    {"name": "backpack", "price": 30},
]


def get_product_price(product):
    return product["price"]


products.sort(key=get_product_price)
print("sorting products", products)


def get_products_by_price(list_, min_, max_):
    left = bisect_left(list_, min_, key=get_product_price)
    right = bisect_right(list_, max_, key=get_product_price)
    return list_[left:right]


print(get_products_by_price(products, 5, 30))
