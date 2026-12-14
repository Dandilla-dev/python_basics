from lesson4_oop.hw3 import is_finite_number


def analyze_sensor_log(
    sensor,
    *readings,
    lower=0,
    upper=100,
    warnings=None,
    **metadata
):
    if warnings is None:
        warnings = []
    elif not isinstance(warnings, list) or not all(
        isinstance(item, str) for item in warnings
    ):
        print("Error: warnings must be a list of strings.")
        return [], None, []

    if not isinstance(sensor, str) or not sensor.strip():
        print("Error: sensor must be a non-empty string.")
        return [], None, warnings

    if (
        not is_finite_number(lower)
        or not is_finite_number(upper)
        or lower > upper
    ):
        print("Error: lower and upper must be valid numbers, with lower <= upper.")
        return [], None, warnings

    accepted = []
    stopped_by_sentinel = False

    print(f"Sensor: {sensor.strip()}")
    for name, value in metadata.items():
        print(f"{name}: {value}")

    for reading in readings:
        if reading is None:
            stopped_by_sentinel = True
            break

        if not is_finite_number(reading):
            warnings.append(f"Reading {reading!r} skipped: not a valid number.")
            continue

        if reading < lower or reading > upper:
            warnings.append(
                f"Reading {reading} skipped: outside the range {lower} to {upper}."
            )
            continue

        accepted.append(reading)
    else:
        print("Log read completely.")

    average = sum(accepted) / len(accepted) if accepted else None

    print(f"Accepted readings: {len(accepted)}")
    print(f"Average: {average}")

    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"- {warning}")

    if stopped_by_sentinel:
        print("Processing stopped at None.")

    return accepted, average, warnings



print(analyze_sensor_log(
    "Thermometer", 20, -5, 25, None, 30,
    lower=0, upper=25, room="Lab 3", unit="C"
))
print(analyze_sensor_log(
    "Hygrometer", 40, 50, 60, lower=0, upper=100, unit="%"
))
print(analyze_sensor_log(
    "Pressure sensor", -3, 150, lower=0, upper=100, unit="kPa"
))

first_result = analyze_sensor_log("Sensor A", -1, lower=0, upper=10)
second_result = analyze_sensor_log("Sensor B", 11, lower=0, upper=10)
print("First call warnings:", first_result[2])
print("Second call warnings:", second_result[2])

print(analyze_sensor_log("Sensor C", "invalid", 5, lower=0, upper=10))
print(analyze_sensor_log("", 5, lower=0, upper=10))
print(analyze_sensor_log("Sensor D", 5, lower=20, upper=10))