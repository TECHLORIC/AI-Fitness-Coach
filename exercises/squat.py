from utils.angle import calculate_angle

def process_squat(results):
    landmarks = results.pose_landmarks.landmark

    hip = [landmarks[24].x, landmarks[24].y]
    knee = [landmarks[26].x, landmarks[26].y]
    ankle = [landmarks[28].x, landmarks[28].y]

    angle = calculate_angle(hip, knee, ankle)

    return angle, knee