from ultralytics import YOLO

# Load pre-trained YOLOv8n model (nano version = lightest)
model = YOLO("yolov8n.pt")

model.train(
    data="C:/Users/Lenovo/PycharmProjects/railway_faults/dataset/data.yaml",  # path to YAML config
    epochs=50,
    imgsz=416,
    batch=2,
    workers=0,
    device="cpu",
    name="yolov8n-custom"
)
