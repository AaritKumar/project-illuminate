import cv2
import numpy as np
import tensorflow as tf
import json
import requests
import time

model = tf.keras.models.load_model("gesture_model.h5")

with open("class_indices.json", "r") as f:
    class_indices = json.load(f)

index_to_label = {}
for label, index in class_indices.items():
    index_to_label[index] = label

label_to_command = {
    "Left_Right": "L",
    "Right_Left": "R",
    "None": None
}

prev_time = 0
cam = cv2.VideoCapture(0)
threshold = 0.70

while True:
    frame = cam.read()[1]

    #Processing Cam Image
    resized = cv2.resize(frame, (64, 64))
    normalized = resized / 255.0
    img = np.expand_dims(normalized, axis=0)

    #Finding Highest Predicted Move
    predictions = model.predict(img, verbose=0)[0]
    predicted_index = int(np.argmax(predictions))
    confidence = float(predictions[predicted_index])
    label = index_to_label[predicted_index]
    command = label_to_command.get(label)

    curr_time = time.time()

    #Sending Command to Flask
    if command is not None and confidence >= threshold:
        if curr_time - prev_time >= 2:
            try:
                requests.post("http://localhost:5000/identify", json={"command": command}, timeout=1)
                prev_time = curr_time
            except:
                pass
    
    #Display Text on Webcam (Temp)
    if confidence >= threshold:
        color = (0, 255, 0)
    else:
        color = (0, 0, 255)

    cv2.putText(frame, f"{label} ({confidence:.0%})", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    if command and confidence >= threshold:
        cv2.putText(frame, f"CMD: {command}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 200, 0), 2)

    cv2.imshow("Gesture Detection", frame)
    cv2.waitKey(1)