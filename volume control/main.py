import cv2
import mediapipe as mp
import pyautogui

x1 = y1 = x2 = y2 = 0

webcam = cv2.VideoCapture(0)

my_hands = mp.solutions.hands.Hands()
drawing_utils = mp.solutions.drawing_utils


while True:
    _,img = webcam.read()
    img = cv2.flip(img,1)
    frame_height, frame_width, _ = img.shape
    rgb_hand = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = my_hands.process(rgb_hand)
    hands = result.multi_hand_landmarks

    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(img,hand)
            landmark = hand.landmark

            for id, landmark in enumerate(landmark):
                x = int(landmark.x * frame_width)
                y = int(landmark.y * frame_height)
                if id == 8:
                    cv2.circle(img, (x,y), 8, (0, 255, 255),3)
                    x1 = x
                    y1 = y

                if id == 4:
                    cv2.circle(img, (x,y), 4, (0, 0, 255),3)
                    x2 = x
                    y2 = y
        dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** (0.5) // 4

        cv2.line(img, (x1,y1),(x2,y2),(0,255,0),5)

        if dist > 50:
            pyautogui.press("volumeup")
        else:
            pyautogui.press("volumedown")




    cv2.imshow("hand control", img)
    key = cv2.waitKey(10)
    if key == 27:
        break

webcam.release()
cv2.destroyAllWindows()