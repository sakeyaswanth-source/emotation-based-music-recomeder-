import cv2
import numpy as np
from tensorflow.keras.models import load_model

emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

model = load_model('fer_model.h5')
face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def detect_emotion(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
    if len(faces) == 0:
        print("No face detected in frame.")  # Debug print
    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_gray = cv2.resize(roi_gray, (48, 48), interpolation=cv2.INTER_AREA)
        roi_gray = roi_gray.astype('float') / 255.0
        roi_gray = np.expand_dims(roi_gray, axis=0)
        roi_gray = np.expand_dims(roi_gray, axis=-1)
        prediction = model.predict(roi_gray)
        print(f"Model prediction probabilities: {prediction}")  # Debug print
        maxindex = int(np.argmax(prediction))
        emotion_label = emotion_labels[maxindex]
        print(f"Detected emotion: {emotion_label}")  # Debug print
        return emotion_label
    return None

if __name__ == "__main__":
    cap = cv2.VideoCapture(0)
    frame_count = 0
    emotion_display = None

    while True:
        ret, frame = cap.read()
        frame_count += 1

        # Process emotion every 3rd frame to increase speed
        if frame_count % 3 == 0:
            emotion_display = detect_emotion(frame)

        if emotion_display:
            cv2.putText(frame, emotion_display, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0,255,0), 3)

        cv2.imshow('Webcam Emotion', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
