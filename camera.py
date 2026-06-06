import cv2
import mediapipe as mp
import numpy as np
import time

class VideoCamera(object):
    def __init__(self):
        # Setup MediaPipe
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
        
        # Open webcam
        self.video = cv2.VideoCapture(0)
        self.video.set(cv2.CAP_PROP_FRAME_WIDTH, 960)
        self.video.set(cv2.CAP_PROP_FRAME_HEIGHT, 540)
        
        # App state
        self.captured_text = ""
        self.last_letter = ""
        self.last_time = time.time()
        self.letter_delay = 2.0
        self.current_letter = "-"

    def __del__(self):
        self.video.release()
        
    def clear_text(self):
        self.captured_text = ""

    def get_finger_states(self, lm):
        states = []
        states.append(1 if lm[4][0] < lm[3][0] else 0)
        tips = [8, 12, 16, 20]
        bases = [6, 10, 14, 18]
        for t, b in zip(tips, bases):
            states.append(1 if lm[t][1] < lm[b][1] else 0)
        return states

    def detect_letter(self, lm):
        f = self.get_finger_states(lm)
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

    def get_landmarks(self, hand_landmarks, w, h):
        return [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks.landmark]

    def get_frame(self):
        ret, frame = self.video.read()
        if not ret:
            return None

        frame = cv2.flip(frame, 1)
        h, w = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)

        self.current_letter = ""

        if result.multi_hand_landmarks:
            for handLms in result.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame, handLms, self.mp_hands.HAND_CONNECTIONS,
                    self.mp_draw.DrawingSpec(color=(0,255,180), thickness=2, circle_radius=4),
                    self.mp_draw.DrawingSpec(color=(255,255,255), thickness=2)
                )
                lm = self.get_landmarks(handLms, w, h)
                self.current_letter = self.detect_letter(lm)

            now = time.time()
            if self.current_letter == self.last_letter and self.current_letter != '?':
                elapsed = now - self.last_time
                progress = min(elapsed / self.letter_delay, 1.0)
                bar_w = int(200 * progress)

                # Draw progress bar on frame
                cv2.rectangle(frame, (20, h-60), (220, h-40), (50,50,50), -1)
                cv2.rectangle(frame, (20, h-60), (20+bar_w, h-40), (0,220,120), -1)
                cv2.putText(frame, f"Hold... {int(progress*100)}%",
                            (20, h-65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)

                if elapsed >= self.letter_delay:
                    self.captured_text += self.current_letter
                    self.last_time = now + 99 # Prevent immediate re-capture
            else:
                self.last_letter = self.current_letter
                self.last_time = now

        # Convert frame to JPEG
        ret, jpeg = cv2.imencode('.jpg', frame)
        return jpeg.tobytes()
