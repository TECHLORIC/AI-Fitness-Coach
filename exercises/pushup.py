from utils.angle import calculate_angle

def process_pushup(results):
    landmarks = results.pose_landmarks.landmark

    shoulder = [landmarks[12].x, landmarks[12].y]
    elbow = [landmarks[14].x, landmarks[14].y]
    wrist = [landmarks[16].x, landmarks[16].y]

    angle = calculate_angle(shoulder, elbow, wrist)

    return angle, elbow