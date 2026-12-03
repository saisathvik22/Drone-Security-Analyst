
def detect_objects(description):
    text = description.lower()
    objects = []

    if "truck" in text or "ford" in text:
        objects.append("Truck")

    if "car" in text:
        objects.append("Car")

    if "person" in text or "people" in text:
        objects.append("Person")

    return objects
