import os
import django
import cv2
from datetime import datetime
from ultralytics import YOLO
from concurrent.futures import ThreadPoolExecutor

# ------------------------------
# Setup Django environment
# ------------------------------
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "railway_faults.settings")
django.setup()

from django.conf import settings
from faults.models import FaultRecord
from faults.tasks import notify_fault

# ------------------------------
# Load YOLO model
# ------------------------------
model = YOLO(
    "C:/Users/Lenovo/PycharmProjects/railway_faults/runs/detect/yolov8n-custom10/weights/best.pt"
)

# ------------------------------
# Open camera
# ------------------------------
cap = cv2.VideoCapture(0)
cv2.namedWindow("Fault Detection", cv2.WINDOW_NORMAL)

# ------------------------------
# Create output folder (one folder only)
# ------------------------------
output_dir = str(settings.MEDIA_ROOT).rstrip()
os.makedirs(output_dir, exist_ok=True)

# ------------------------------
# Thread pool for background saving
# ------------------------------
executor = ThreadPoolExecutor(max_workers=2)

# ------------------------------
# Function to save faults & notify
# ------------------------------
def save_fault_and_notify(frame, label, conf, timestamp):
    """
    Save fault image, record in DB, and trigger notification.
    Runs in background thread so camera loop never freezes.
    """
    try:
        filename = f"{label}_{timestamp}.jpg"
        local_path = os.path.join(output_dir, filename)

        # Save full frame
        cv2.imwrite(local_path, frame)

        # Auto-confirm faults
        confirmed = conf >= 0.6

        # Save record to DB
        record = FaultRecord.objects.create(
            image=filename,  # just the filename
            status="pending",
            confirmed=confirmed,
            sent_to_service=False
        )

        # Async notification
        if confirmed:
            try:
                notify_fault.delay(record.id)
            except Exception as e:
                print(f"[WARNING] Could not send async notification: {e}")

        print(f"[INFO] Fault saved: {filename}")

    except Exception as e:
        print(f"[ERROR] Failed to save fault: {e}")

# ------------------------------
# Fault detection loop
# ------------------------------
try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Camera not returning frames")
            break

        results = model(frame, conf=0.7, iou=0.5)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                conf = float(box.conf[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(
                    frame,
                    f"{label} {conf:.2f}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 255),
                    2,
                )

                # Save image & DB record in background thread
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                executor.submit(save_fault_and_notify, frame.copy(), label, conf, timestamp)

        # Display camera frame
        cv2.imshow("Fault Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

except KeyboardInterrupt:
    print("[INFO] Interrupted by user")

finally:
    cap.release()
    cv2.destroyAllWindows()
    executor.shutdown(wait=True)
