# main.py

from utils.config import prototxt_path, model_path
from utils.face_detection import FaceDetector
from utils.controller import GameController
import cv2
import time
import logging

logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')

def main():
    last_move = ''
    detector = FaceDetector(prototxt_path, model_path)
    controller = GameController()

    cap = cv2.VideoCapture(0)
    while not cap.isOpened():
        cap = cv2.VideoCapture(0)

    prev_time = 0
    count = 0
    init = False

    frame_width, frame_height = int(cap.get(3)), int(cap.get(4))
    bbox = controller.define_bbox(frame_width, frame_height)

    logging.info("System initialized. Awaiting user to align face in control zone.")

    while True:
        ret, frame = cap.read()
        if not ret:
            logging.warning("Webcam read failed.")
            break

        frame = cv2.flip(frame, 1)
        faces = detector.detect_faces(frame)
        frame = detector.draw_faces(frame, faces)
        frame = controller.draw_control_zone(frame, bbox)

        if count % 2 == 0:
            if not init and controller.is_face_in_zone(faces, bbox):
                init = True
                logging.info("Game started via face alignment.")
                controller.click_to_start()
                last_move = 'center'
            elif init:
                last_move = controller.process_movement(faces, bbox, last_move)

        curr_time = time.time()
        fps = int(1 / (curr_time - prev_time)) if prev_time else 0
        prev_time = curr_time
        cv2.putText(frame, f"{fps} FPS", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        cv2.imshow("Face Controller", frame)
        count += 1

        if cv2.waitKey(5) == 27:
            logging.info("Game exited by user.")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
