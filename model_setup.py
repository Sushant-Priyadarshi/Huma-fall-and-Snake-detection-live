from ultralytics import YOLO

# Download pretrained YOLOv8 model (for snake detection)
model = YOLO('snake_model3.pt')  # n = nano, small and fast
#model.export(format='onnx')  # Optional: if you want ONNX version
