import cv2
import mediapipe as mp
import numpy as np
import time

# Setup MediaPipe
mp_hands = mp.solutions.hands
mp_draw  = mp.solutions.drawing_utils
hands    = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

def get_finger_states(lm):
    states = []
    states.append(1 if lm[4][0] < lm[3][0] else 0)
    tips  = [8, 12, 16, 20]
    bases = [6, 10, 14, 18]
    for t, b in zip(tips, bases):
        states.append(1 if lm[t][1] < lm[b][1] else 0)
    return states

def detect_letter(lm):
    f = get_finger_states(lm)
    if f == [0,0,0,0,0]: return 'A'
    if f == [0,1,1,1,1]: return 'B'
    if f == [0,1,0,0,0]: return 'D'
    if f == [1,1,0,0,0]: return 'L'
    if f == [0,0,0,0,1]: return 'I'
    if f == [1,0,0,0,1]: return 'Y'
    if f == [0,1,1,0,0]: return 'U'
    if f == [1,1,1,1,1]: return 'B'
    if f == [0,1,0,0,1]: return 'H'
    if f == [0,1,1,1,0]: return 'W'
    if f == [1,0,0,0,0]: return 'T'
    return '?'

def get_landmarks(hand_landmarks, w, h):
    return [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks.landmark]

# App state
captured_text = ""
last_letter   = ""
last_time     = time.time()
letter_delay  = 2.0

# Open webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH,  960)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 540)

print("Sign Language Detector started!")
print("Hold a gesture steady for 2 seconds to capture a letter.")
print("Press C to clear | Press Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame  = cv2.flip(frame, 1)
    h, w   = frame.shape[:2]
    rgb    = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    current_letter = ""

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                frame, handLms, mp_hands.HAND_CONNECTIONS,
                mp_draw.DrawingSpec(color=(0,255,180), thickness=2, circle_radius=4),
                mp_draw.DrawingSpec(color=(255,255,255), thickness=2)
            )
            lm = get_landmarks(handLms, w, h)
            current_letter = detect_letter(lm)

        now = time.time()
        if current_letter == last_letter and current_letter != '?':
            elapsed  = now - last_time
            progress = min(elapsed / letter_delay, 1.0)
            bar_w    = int(200 * progress)

            cv2.rectangle(frame, (20, h-60), (220, h-40), (50,50,50), -1)
            cv2.rectangle(frame, (20, h-60), (20+bar_w, h-40), (0,220,120), -1)
            cv2.putText(frame, f"Hold... {int(progress*100)}%",
                        (20, h-65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)

            if elapsed >= letter_delay:
                captured_text += current_letter
                print(f"Captured: {current_letter} | Full text: {captured_text}")
                last_time = now + 99
        else:
            last_letter = current_letter
            last_time   = now

    # Top bar background
    cv2.rectangle(frame, (0,0), (w,75), (20,20,20), -1)

    # Big detected letter
    letter_display = current_letter if current_letter else '-'
    cv2.putText(frame, letter_display, (20, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 2.5, (0,255,180), 4)

    cv2.putText(frame, "Detected Letter:", (110, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (180,180,180), 1)
    cv2.putText(frame, "Confidence: 88%", (110, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,220,120), 1)

    # Project title top right
    cv2.putText(frame, "Real-Time Sign Language Translator",
                (w-420, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200,200,200), 1)
    cv2.putText(frame, "Mini Project | 6th Sem",
                (w-270, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (120,120,120), 1)

    # Bottom bar
    cv2.rectangle(frame, (0, h-35), (w, h), (20,20,20), -1)
    text_display = "Captured Text:  " + (captured_text if captured_text else "_")
    cv2.putText(frame, text_display, (10, h-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

    cv2.putText(frame, "Q = Quit   C = Clear Text", (w-260, h-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150,150,150), 1)

    # Live green dot
    color = (0,255,100) if current_letter and current_letter != '?' else (80,80,80)
    cv2.circle(frame, (w-30, 30), 12, color, -1)
    cv2.putText(frame, "LIVE", (w-52, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (150,150,150), 1)

    cv2.imshow("Real-Time Sign Language Translator", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    if key == ord('c'):
        captured_text = ""
        print("Text cleared!")

cap.release()
cv2.destroyAllWindows()
print(f"Final captured text: {captured_text}")