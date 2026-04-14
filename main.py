from detection.detect import detect_objects
from bridge.bridge import pass_metadata
from logic.speed_logic import check_speeding
from api.api_handler import send_event

VIDEO_PATH = "video.mp4"

def run_pipeline():
    for detections in detect_objects(VIDEO_PATH):

        metadata = pass_metadata(detections)

        events = check_speeding(metadata)

        for event in events:
            print("Speeding detected:", event)
            send_event(event)

if __name__ == "__main__":
    run_pipeline()
