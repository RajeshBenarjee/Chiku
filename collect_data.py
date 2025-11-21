# collect_data.py

import cv2
import mediapipe as mp
import csv
import os

# Initialize MediaPipe and drawing
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Create folder
os.makedirs("data", exist_ok=True)

# Open CSV file to append data
csv_file = open("data/gestures.csv", "a", newline="")
csv_writer = csv.writer(csv_file)

# Ask user for the label (1–6 or "out")
label = input("Enter the gesture label (1-6 or out): ")

# Open webcam
cap = cv2.VideoCapture(0)
print("[INFO] Press 's' to save frame, 'q' to quit.")

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)  # Mirror the image
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Extract 21 (x, y) landmark pairs
            landmarks = []
            for lm in hand_landmarks.landmark:
                landmarks.append(round(lm.x, 4))
                landmarks.append(round(lm.y, 4))

            # Save data if 's' key is pressed
            key = cv2.waitKey(1)
            if key == ord('s'):
                csv_writer.writerow([label] + landmarks)
                print(f"[+] Saved {label} sample")

    cv2.putText(frame, f"Label: {label}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.imshow("Collecting Hand Data", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
csv_file.close()
cap.release()
cv2.destroyAllWindows()
