import librosa
import numpy as np

def extract_features(audio_path):

    y, sr = librosa.load(audio_path, sr=16000)

    mfcc = librosa.feature.mfcc(
        y=y,
        sr=sr,
        n_mfcc=13
    )

    zcr = librosa.feature.zero_crossing_rate(y)

    spectral_centroid = librosa.feature.spectral_centroid(
        y=y,
        sr=sr
    )

    spectral_flatness = librosa.feature.spectral_flatness(y=y)

    features = np.hstack([
        np.mean(mfcc, axis=1),
        np.mean(zcr),
        np.mean(spectral_centroid),
        np.mean(spectral_flatness)
    ])

    return features