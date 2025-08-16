# face_detection.py

import cv2
import numpy as np

class FaceDetector:
    def __init__(self, prototxt_path, model_path):
        self.net = cv2.dnn.readNetFromCaffe(prototxt_path, model_path)

    def detect_faces(self, frame, confidence_threshold=0.5):
        (h, w) = frame.shape[:2]
        blob = cv2.dnn.blobFromImage(
            cv2.resize(frame, (300, 300)),
            1.0,
            (300, 300),
            (104.0, 177.0, 123.0))
        self.net.setInput(blob)
        detections = self.net.forward()

        detected_faces = []
        for i in range(detections.shape[2]):
            confidence = detections[0, 0, i, 2]
            if confidence > confidence_threshold:
                box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                (startX, startY, endX, endY) = box.astype("int")
                detected_faces.append({
                    'start': (startX, startY),
                    'end': (endX, endY),
                    'confidence': confidence
                })
        return detected_faces

    def draw_faces(self, frame, detected_faces):
        for face in detected_faces:
            cv2.rectangle(frame, face['start'], face['end'], (0, 255, 0), 2)
        return frame
