import cv2
import mediapipe as mp

def detect_sign():
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands()

    cap = cv2.VideoCapture(0)

    while True:
        success, img = cap.read()
        if not success:
            break

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(imgRGB)

        if results.multi_hand_landmarks:
            cap.release()
            return "A"  # placeholder

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    return "No sign"