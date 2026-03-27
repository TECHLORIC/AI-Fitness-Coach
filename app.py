import cv2
import numpy as np
import pandas as pd

from pose_module import PoseDetector
from utils.counter import RepCounter
from utils.timer import WorkoutTimer

from exercises.bicep import process_bicep
from exercises.squat import process_squat
from exercises.pushup import process_pushup

exercise_choice = input("Choose exercise (bicep/squat/pushup): ")

cap = cv2.VideoCapture(0)

pose_detector = PoseDetector()
timer = WorkoutTimer()

if exercise_choice == "bicep":
    counter = RepCounter(down_threshold=160, up_threshold=40)
elif exercise_choice == "squat":
    counter = RepCounter(down_threshold=170, up_threshold=90)
elif exercise_choice == "pushup":
    counter = RepCounter(down_threshold=160, up_threshold=60)
else:
    print("Invalid exercise")
    exit()
    
reps = 0
stage = None
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    image, results = pose_detector.detect(frame)

    if results.pose_landmarks:
        if exercise_choice == "bicep":
            angle, joint = process_bicep(results)
        elif exercise_choice == "squat":
            angle, joint = process_squat(results)
        elif exercise_choice == "pushup":
            angle, joint = process_pushup(results)

        reps, stage = counter.update(angle)

        cv2.putText(image, str(int(angle)),
                    tuple(np.multiply(joint, [640, 480]).astype(int)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (255, 255, 255), 2)

    image = pose_detector.draw_landmarks(image, results)

    elapsed = timer.get_time()

    cv2.rectangle(image, (0, 0), (300, 120), (0, 0, 0), -1)

    cv2.putText(image, f"REPS: {reps}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.putText(image, f"STAGE: {stage}", (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.putText(image, f"TIME: {elapsed}s", (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    cv2.imshow("AI Virtual Fitness Coach", image)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# Save workout log
data = {
    "Exercise": exercise_choice,
    "Reps": reps,
    "Duration": elapsed
}

df = pd.DataFrame([data])
df.to_csv("data/workout_log.csv", mode="a", header=False, index=False)

cap.release()
cv2.destroyAllWindows()