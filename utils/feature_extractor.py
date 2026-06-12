# utils/feature_extractor.py

import librosa
import numpy as np

def extract_features(audio_path):

    y, sr = librosa.load(audio_path, sr=16000)

    mfcc = np.mean(
        librosa.feature.mfcc(
            y=y,
            sr=sr,
            n_mfcc=20
        ),
        axis=1
    )

    chroma = np.mean(
        librosa.feature.chroma_stft(
            y=y,
            sr=sr
        ),
        axis=1
    )

    mel = np.mean(
        librosa.feature.melspectrogram(
            y=y,
            sr=sr
        ),
        axis=1
    )

    zcr = np.mean(
        librosa.feature.zero_crossing_rate(y)
    )

    centroid = np.mean(
        librosa.feature.spectral_centroid(
            y=y,
            sr=sr
        )
    )

    flatness = np.mean(
        librosa.feature.spectral_flatness(y=y)
    )

    features = np.hstack([
        mfcc,
        chroma,
        mel[:20],
        zcr,
        centroid,
        flatness
    ])

    return features