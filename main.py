import cv2
import time
import numpy as np
from core.hand_tracker import HandTracker
from core.gesture_detector import GestureDetector
from core.mouse_controller import MouseController
from utils.smoothing import Smoother

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

tracker = HandTracker()
gesture = GestureDetector()
mouse = MouseController()
smoother = Smoother()

pTime = 0
frameR = 100

while True:
    success, img = cap.read()
    img = tracker.find_hands(img)
    lmList = tracker.find_position(img)

    if len(lmList) != 0:
        fingers = tracker.fingers_up(lmList)

        x1, y1 = lmList[8][1], lmList[8][2]
        x2, y2 = lmList[12][1], lmList[12][2]

       
        if fingers[1] == 1 and fingers[2] == 0:
            screen_w, screen_h = mouse.screen_width, mouse.screen_height
            cam_w, cam_h = 1280, 720

            x3 = np.interp(x1, (frameR, cam_w - frameR), (0, screen_w))
            y3 = np.interp(y1, (frameR, cam_h - frameR), (0, screen_h))

            smooth_x, smooth_y = smoother.smooth(x3, y3)
            mouse.move(smooth_x, smooth_y)

        
        length = gesture.find_distance(lmList[4], lmList[8], img)
        if length < 40:
            mouse.click()
            time.sleep(0.3)

        
        if fingers[1] == 1 and fingers[2] == 1:
            mouse.right_click()
            time.sleep(0.3)

       
        if sum(fingers) == 5:
            mouse.double_click()
            time.sleep(0.5)

        
        if fingers[2] == 1 and fingers[1] == 0:
            mouse.scroll(30)

    
    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50),
                cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

    cv2.imshow("VisionMouse", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()