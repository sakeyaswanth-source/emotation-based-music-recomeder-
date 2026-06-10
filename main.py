import cv2
from emotion_detector import detect_emotion
from youtube_recommendation import recommend_song
import webbrowser

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

last_emotion = None

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        print("Warning: Frame not captured correctly")
        continue

    emotion = detect_emotion(frame)
    if emotion:
        last_emotion = emotion
        cv2.putText(frame, emotion, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0,255,0), 3)

    cv2.imshow('Webcam Emotion', frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        print("Quitting without recommendation.")
        break

    if key == ord('r'):
        # Recommend song based on last detected emotion
        if last_emotion:
            print(f"Recommendation triggered for emotion: {last_emotion}")
            title, videoId = recommend_song(last_emotion)
            if videoId:
                print(f"Recommended Song: {title}")
                webbrowser.open(f"https://www.youtube.com/watch?v={videoId}")
            else:
                print("No video found for this emotion.")
        else:
            print("No emotion detected yet to recommend a song.")
        break  # Stop webcam loop after recommendation

cap.release()
cv2.destroyAllWindows()
