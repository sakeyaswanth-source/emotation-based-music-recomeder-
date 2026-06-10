import pandas as pd
import numpy as np

def load_fer2013(csv_path='fer2013.csv'):
    data = pd.read_csv(csv_path)
    pixels = data['pixels'].tolist()
    faces = []
    for pixel_sequence in pixels:
        face = [int(pixel) for pixel in pixel_sequence.split(' ')]
        faces.append(face)
    faces = np.array(faces).reshape(-1, 48, 48, 1)
    faces = faces / 255.0
    emotions = pd.get_dummies(data['emotion']).values
    return faces, emotions

if __name__ == "__main__":
    faces, emotions = load_fer2013()
    np.save('faces.npy', faces)
    np.save('emotions.npy', emotions)
