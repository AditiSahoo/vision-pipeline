import random

def check_speeding(detections):
    events = []

    for obj in detections:
        speed = random.randint(20, 120)

        if speed > 60:
            events.append({
                "label": obj["label"],
                "speed": speed
            })

    return events
