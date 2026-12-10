print('**********First Task**********')
def print_comfortable_humidity(values):
    found = False
    for v in values:
        if v < 30 or v > 60:
            continue
        print(v)
        found = True
    if not found:
        print("No comfortable humidity values found")

values = [20, 30, 40, 50, 60, 70]
values1 = []
values2 = [9,8,10,29,0, 69, 99]
print_comfortable_humidity(values)
print(values)
print_comfortable_humidity(values1)
print(values1)
print_comfortable_humidity(values2)
print(values2)


print('**********Second Task**********')
def make_order(product, price, quantity=1, currency="ILS"):
    total_cost = quantity * price
    return f"{quantity} x {product}: {total_cost:.2f} {currency}"

print(make_order("Apple", 10))
print(make_order("Banana", 5, 2))
print(make_order(price=15, currency= "EUR", product="Rioja reserva"))
print(make_order("Mango", 10, 3, currency = "USD"))


print('**********Third Task**********')
def find_severely_delayed(trains, threshold=30):
    for number, delay in trains:
        if delay < threshold:
            continue
        break
    else:
        number = None
        print("No severely delayed trains")
    return number


trains_start = [(110, 45), (220, 5), (330, 60)]
trains_end = [(110, 0), (220, 10), (330, 25), (440, 35)]
trains_none = [(110, 0), (220, 12), (330, 29)]
print(find_severely_delayed(trains_start))
print(find_severely_delayed(trains_end))
print(find_severely_delayed(trains_none))


print('**********Fourth Task**********')
def analyze_sensor_log(sensor, *readings, lower=0, upper=100, warnings=None, **metadata):
    print({sensor})
    valid_readings = []
    if warnings is None:
        warnings = []
    for reading in readings:
        if reading is None:
            break
        if reading < lower or reading > upper:
            warnings.append(f"Reading: {reading} is out of range")
            continue
        valid_readings.append(reading)
    else:
        print("Log fully read")
    if valid_readings:
        avg = round(sum(valid_readings) / len(valid_readings), 2)
    else:
        avg = None
    for key, value in metadata.items():
        print(f"{key}: {value}")

    return (valid_readings, avg, warnings)

print("Check 1")
print(analyze_sensor_log("Thermo", 25, -5, 40, 120, 60,  room="Lab 3", unit="C"))
print("Check 2")
print(analyze_sensor_log("Hygro", 50, 70, None, 30, 90))
print("Check 3")
print(analyze_sensor_log("Thermo", 10, 20, 30))
print("Check 4")
print(analyze_sensor_log("Thermo", 150, -10, 200))
print("Check 5")
print(analyze_sensor_log("Thermo", 150, 20))
print(analyze_sensor_log("Thermo", 300, 40))
