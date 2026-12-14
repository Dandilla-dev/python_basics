import math


def is_finite_number(value):
    return type(value) is int or (
            type(value) is float and math.isfinite(value)
    )


# val = 10
# print(isinstance(val, int))
# print(isinstance(val, object))
# val1 = True
# print(isinstance(val1, int))
# val2 = 1, True, "cat"
# print(type(val2))
# print(type(val1).__mro__)
# print(type(val2).__mro__)
# print(type(val).__mro__)
# # infinity nan
# nan_value = float("nan")
# print(nan_value)
# print(type(nan_value))
# inf_value = float("inf")
# print(inf_value)
# print(type(inf_value))
# nan_v = math.nan
# inf_v = math.inf
# print(nan_v)
# print(type(nan_v))
# print(inf_v)
# print(type(inf_v))
# # str_value = float("string_1")
# # print(str_value)
# print(nan_v == nan_v)
# print(nan_v < 100)
# print(nan_v > 100)
# print(nan_v == 100)


def print_comfortable_humidity(values):
    if not isinstance(values, list | tuple):
        return
    for value in values:
        if not is_finite_number(value):
            print(f"skipping {value}")
            continue
        if value < 30 or value > 60:
            continue
        print(value)


humidity = [22, 30, 45, 60, 61]
print_comfortable_humidity(humidity)
humidity = [22, "111", 30, 45, 60, 61]
print_comfortable_humidity(humidity)
print_comfortable_humidity([])
print_comfortable_humidity([5, 80])
humidity = [22, float("nan"), 30, 45, 60, 61]
print_comfortable_humidity(humidity)


def make_order(product, price, quantity=1, currency="ILS"):
    if not isinstance(product, str) or not product.strip():
        return None
    if not is_finite_number(price) or price < 0:
        return None
    if type(quantity) is not int or quantity <= 0:
        return None
    if not isinstance(currency, str) or not currency.strip():
        return None
    total = price * quantity
    return f"{quantity} {product.strip()}: {total:.2f} {currency.strip()}"


print(bool(""))
print(not "   ".strip())
print(not "ils".strip())
print(not isinstance(1111, str))
print(make_order("Notebook", 13.5))
print(make_order("Notebook", 13.5, quantity=2))
print(make_order("Notebook", 13.5, quantity=3, currency="USD"))
print(make_order("Notebook", 13.5, quantity=-3, currency="USD"))
print(make_order("Notebook", 13.5, quantity=3, currency=111))
print(make_order("Notebook", "13.5", quantity=3, currency="USD"))
print(make_order(111, 13.5, quantity=3, currency="USD"))
print(make_order("Notebook", 13.5, quantity=-3, currency="USD"))
print(make_order("Notebook", -13.5, quantity=3, currency="USD"))


def severely_delayed(trains, threshold=30):
   if not isinstance(trains, (list, tuple)):
       return None
   if not is_finite_number(threshold) or threshold<0:
       return None
   for train in trains:
       if not isinstance(train,(list, tuple)) or len(train)!=2:
           return None
       number, delay = train
       valid_number = ((type(number) is int and number>=0) or
                       (isinstance(number, str)) and bool(number.strip())  )
       if not valid_number:
           return None
       if delay is not None and (not is_finite_number(delay) or delay<0):
           return None
   for number, delay in trains:
       if delay is None or delay < threshold:
           continue
       return number
   else:
       print("no severely delayed trains found")
       return None


print(severely_delayed([("A12", None), ("B12", 20), ("C12", 35)]))
print(severely_delayed([("A12", 5), ("B12", 20), ("C12", 25)]))
print(severely_delayed([("A12", "5"), ("B12", 20), ("C12", 35)]))
print(severely_delayed([("A12", 5), ("B12", 20), ("C12", 35)], 15))
