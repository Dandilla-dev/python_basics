# {"method": "GET", "path": "/api/rooms", "status":200}
# "status":200
# {200: 4, 404: 1...}
def count_status_codes(requests):
    counts = {}
    for request in requests:
        if not isinstance(request, dict):
            continue
        status = request.get("status")
        if type(status) is not int:
            continue
        if status < 100 or status > 599:
            continue
        if status in counts:
            counts[status] += 1
        else:
            counts[status] = 1

    return counts
