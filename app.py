import streamlit as st
import cv2
import numpy as np
import webbrowser
from emotion_detector import detect_emotion  # Your updated function

# ---------------- Emotion → Multiple YouTube Playlist Links ----------------
emotion_playlists = {
    "Happy": [
        "https://youtube.com/playlist?list=PLly-TUf5K3sj-sK5Kg5gczrT30Bcz4xZZ&si=J4IoX1iubmDBFyMS",
        
        

    ],
    "Sad": [
        "https://youtube.com/playlist?list=PLly-TUf5K3shXVJNyTEaQi4b7nc0pVI2J&si=hRv3WNay15io7buQ",
        
    ],
    "Angry": [
        
        "https://youtube.com/playlist?list=PLBM3z7O23-Kdzzpt5ZdeZr1P9P6RJkVlL&si=Fku5GWdIEiSSkr7X"
    
    ],
    "Neutral": [
        "https://youtu.be/-19EvIcr9ZA?si=ll7ktI3Vw2I62T3t"
        
        
    ],
    "Surprise": [
        "https://youtu.be/S1jo8K4kDJc?si=7xd2MM8Tr-4tgsJH"
    ]
}

def open_playlists(emotion_label):
    """Open ALL playlists for the detected emotion."""
    main_emotion = emotion_label.split(" ")[0]
    if main_emotion in emotion_playlists:
        for playlist in emotion_playlists[main_emotion]:
            webbrowser.open_new_tab(playlist)
    else:
        webbrowser.open_new_tab("https://www.youtube.com/feed/trending")

# ---------------- Streamlit UI ----------------
st.title("🎵 Emotion-Based You Tube Music Recommender")
st.write("Click **Start** to detect your emotion. Click **Stop** when ready to get song recommendations!")

stframe = st.empty()
stop_button = st.button("Stop")

if "cap" not in st.session_state:
    st.session_state.cap = None
if "detected_emotions" not in st.session_state:
    st.session_state.detected_emotions = []

start_button = st.button("Start")
if start_button:
    st.session_state.cap = cv2.VideoCapture(0)
    st.session_state.detected_emotions = []
    st.write("Detecting emotion... Please keep your face visible to the camera.")

# ---------------- Live camera feed ----------------
if st.session_state.cap is not None:
    cap = st.session_state.cap
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            st.write("Failed to capture frame. Check your camera.")
            break

        # Ensure 3 channels
        if len(frame.shape) == 2:
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)

        try:
            emotion_label = detect_emotion(frame)
            st.session_state.detected_emotions.append(emotion_label)

            if len(st.session_state.detected_emotions) > 5:
                st.session_state.detected_emotions.pop(0)

            smoothed_emotion = max(set(st.session_state.detected_emotions), 
                                   key=st.session_state.detected_emotions.count)

        except Exception as e:
            st.write(f"Error detecting emotion: {e}")
            smoothed_emotion = "Neutral (0%)"

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        stframe.image(frame_rgb, channels="RGB", caption=f"Detected Emotion: {smoothed_emotion}")

        if stop_button:
            st.write(f"Detected emotion: **{smoothed_emotion}**")
            st.write("Opening all playlists for your mood 🎶...")
            open_playlists(smoothed_emotion)
            break

    cap.release()
    cv2.destroyAllWindows()
    st.session_state.cap = None