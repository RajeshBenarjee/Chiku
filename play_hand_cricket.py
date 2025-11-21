import cv2
import mediapipe as mp
import numpy as np
import joblib
import time
import os

# Load trained model using joblib
model = joblib.load("models/hand_gesture_model.pkl")

# Mediapipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# UI Assets
duck_img = cv2.imread("assets/duck.jpeg")
celebration_img = cv2.imread("assets/century.jpeg")

# Score tracking
score = 0
highest_score = 0

# Initialize camera
cap = cv2.VideoCapture(0)

with mp_hands.Hands(max_num_hands=1) as hands:
    last_prompt_time = time.time()
    waiting_for_batsman = True

    print("Game started. Show gestures on prompt.")
    
    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(img_rgb)

        current_time = time.time()

        # Show prompt every 2 seconds
        if current_time - last_prompt_time > 2:
            waiting_for_batsman = True
            last_prompt_time = current_time

        gesture = None

        if result.multi_hand_landmarks and waiting_for_batsman:
            for hand_landmarks in result.multi_hand_landmarks:
                landmarks = []
                for lm in hand_landmarks.landmark:
                    landmarks.append(lm.x)
                    landmarks.append(lm.y)

                landmarks = np.array(landmarks).reshape(1, -1)
                prediction = model.predict(landmarks)
                gesture = prediction[0]
                waiting_for_batsman = False

                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        # Once a gesture is recognized
        if gesture is not None and not waiting_for_batsman:
            batsman = gesture
            bowler = np.random.randint(1, 11)

            if batsman == bowler:
                text = "OUT!"
                highest_score = max(highest_score, score)

                # Draw bowler and out text
                cv2.putText(frame, f"Bowler: {bowler}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 100, 100), 2)
                cv2.putText(frame, text, (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

                # Duck display if score was 0
                if score == 0 and duck_img is not None:
                    frame[0:duck_img.shape[0], 0:duck_img.shape[1]] = duck_img

                # Show result for 3 seconds, then exit
                cv2.imshow("Hand Cricket", frame)
                cv2.waitKey(300000)
                break  # End game
            else:
                score += batsman
                text = f"Runs Scored: {batsman}"

                # Draw score info
                cv2.putText(frame, f"Bowler: {bowler}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 100, 100), 2)
                cv2.putText(frame, text, (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                # Delay to show score before next round
                cv2.imshow("Hand Cricket", frame)
                cv2.waitKey(3000)  # Show result for 3 seconds
                continue  # Skip to next loop

        # Show running score
        cv2.putText(frame, f"Score: {score}", (10, h - 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 2)
        cv2.putText(frame, f"High Score: {highest_score}", (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

        # Celebration for 100+
        if score >= 100 and celebration_img is not None:
            frame[0:celebration_img.shape[0], 0:celebration_img.shape[1]] = celebration_img

        cv2.imshow("Hand Cricket", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release and close
cap.release()
cv2.destroyAllWindows()
