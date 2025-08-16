# controller.py

import pyautogui as gui
import cv2

class GameController:
    def __init__(self):
        gui.PAUSE = 0

    def define_bbox(self, width, height):
        return [width // 2 - 150, width // 2 + 150, height // 2 + 200, height // 2 - 200]  # left_x, right_x, bottom_y, top_y

    def draw_control_zone(self, frame, bbox):
        return cv2.rectangle(frame, (bbox[0], bbox[3]), (bbox[1], bbox[2]), (0, 0, 255), 2)

    def is_face_in_zone(self, faces, bbox):
        for face in faces:
            x1, y1 = face['start']
            x2, y2 = face['end']
            if x1 > bbox[0] and x2 < bbox[1] and y1 > bbox[3] and y2 < bbox[2]:
                return True
        return False

    def process_movement(self, faces, bbox, last_move):
        for face in faces:
            x1, y1 = face['start']
            x2, y2 = face['end']

            if self.is_face_in_zone(faces, bbox):
                return 'center'

            if last_move == 'center':
                if x1 < bbox[0]:
                    gui.press('left')
                    return 'left'
                elif x2 > bbox[1]:
                    gui.press('right')
                    return 'right'
                elif y2 > bbox[2]:
                    gui.press('down')
                    return 'down'
                elif y1 < bbox[3]:
                    gui.press('up')
                    return 'up'
        return last_move

    def click_to_start(self):
        gui.click(x=500, y=500)
