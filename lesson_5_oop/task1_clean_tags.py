def normalize_tags(tags):
    normalized = set()

    for tag in tags:
        cleaned = tag.strip().lower()
        if cleaned:
            normalized.add(cleaned)

    return normalized


def clean_tags(raw_tags, allowed_tags):
    allowed = normalize_tags(allowed_tags)
    raw = normalize_tags(raw_tags)

    accepted_tags = sorted(raw & allowed)
    unknown_tags = sorted(raw - allowed)

    return accepted_tags, unknown_tags


raw_tags = [" Python ", "JAVASCRIPT", "python", "", " HTML ", "unknown"]
allowed_tags = ["python", "javascript", "html", "css"]

accepted, unknown = clean_tags(raw_tags, allowed_tags)



print("Allowed tags:", accepted)
print("Unknown tags:", unknown)
print("Empty input:", clean_tags([], allowed_tags))



temp =1,2,3,4
print(type(temp))
