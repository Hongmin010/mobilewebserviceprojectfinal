import time
import requests
import cv2
import torch

BASE_URL = "http://127.0.0.1:8000"
TOKEN = "8e0cc4bd1eaa8f6be26e7459567ee93bf3d71afa"
SECURITY_KEY = "DEV_SHARED_KEY"

TARGET_SEAT_PK = 1      # A-01
TARGET_SEAT_NAME = "A-01"

CONF_TH = 0.25  # 감도 좀 높임(더 잘 잡게)
PRESENT_FRAMES_TO_OCCUPY = 2
ABSENT_FRAMES_TO_EMPTY = 10
POST_COOLDOWN_SEC = 1.5

def post_event(new_state: str, confidence: float):
    headers = {
        "Authorization": f"Token {TOKEN}",
        "X-SECURITY-KEY": SECURITY_KEY,
    }
    payload = {"seat_pk": TARGET_SEAT_PK, "new_state": new_state, "confidence": float(confidence)}
    r = requests.post(
        f"{BASE_URL}/api/seat-events/",
        headers=headers,
        json=payload,                 
        timeout=10,
    )

    r.raise_for_status()

def main():
    model = torch.hub.load("ultralytics/yolov5", "yolov5s", pretrained=True)
    model.conf = CONF_TH
    model.classes = [0]  # person만

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("카메라 열기 실패")

    last_state = None
    last_post_ts = 0.0
    present = 0
    absent = 0

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        results = model(frame, size=640)
        det = results.xyxy[0]  # x1 y1 x2 y2 conf cls
        person_found = len(det) > 0
        conf = float(det[:, 4].max().item()) if len(det) > 0 else 0.1

        if person_found:
            present += 1
            absent = 0
        else:
            absent += 1
            present = 0

        desired = last_state
        if present >= PRESENT_FRAMES_TO_OCCUPY:
            desired = "OCCUPIED"
        elif absent >= ABSENT_FRAMES_TO_EMPTY:
            desired = "EMPTY"

        now = time.time()
        if desired is not None and desired != last_state and (now - last_post_ts) >= POST_COOLDOWN_SEC:
            print(f"[{TARGET_SEAT_NAME}] {last_state} -> {desired} (found={person_found}, conf={conf:.2f})")
            try:
                post_event(desired, conf)
                last_state = desired
                last_post_ts = now
            except Exception as e:
                print("서버 전송 실패:", e)

        cv2.putText(frame,
                    f"{TARGET_SEAT_NAME}={last_state or 'UNKNOWN'} found={person_found} p={present} a={absent}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)
        cv2.imshow("YOLOv5 Presence -> Seat", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
