import numpy as np

from dtmf_generator import FS, dtmf, LOW, HIGH


# DTMF DETECTION USING FFT

def detect_frame(frame):

    if len(frame) == 0:
        return None

    if np.sqrt(np.mean(frame ** 2)) < 0.005:
        return None

    nfft = 8192

    spectrum = np.abs(
        np.fft.rfft(
            frame * np.hanning(len(frame)),
            n=nfft
        )
    )

    frequencies = np.fft.rfftfreq(nfft, 1 / FS)

    def peak(target):

        indexes = np.where(
            np.abs(frequencies - target) <= 25
        )[0]

        return np.max(spectrum[indexes]) if len(indexes) else 0

    low_values = [peak(f) for f in LOW]
    high_values = [peak(f) for f in HIGH]

    li = np.argmax(low_values)
    hi = np.argmax(high_values)

    low_sorted = sorted(low_values, reverse=True)
    high_sorted = sorted(high_values, reverse=True)

    if low_sorted[0] < 0.1 or high_sorted[0] < 0.1:
        return None

    if low_sorted[0] < 1.25 * (low_sorted[1] + 1e-9):
        return None

    if high_sorted[0] < 1.25 * (high_sorted[1] + 1e-9):
        return None

    selected = (LOW[li], HIGH[hi])

    for digit, pair in dtmf.items():

        if pair == selected:
            return digit

    return None


# DECODE COMPLETE SIGNAL

def decode_audio(signal):

    frame_size = int(0.04 * FS)
    hop_size = int(0.01 * FS)

    detected = [
        detect_frame(signal[i:i + frame_size])
        for i in range(
            0,
            len(signal) - frame_size + 1,
            hop_size
        )
    ]

    result = []
    previous = None
    count = 0

    for digit in detected:

        if digit == previous and digit is not None:
            count += 1

        else:

            if previous is not None and count >= 4:
                result.append(previous)

            previous = digit
            count = 1

    if previous is not None and count >= 4:
        result.append(previous)

    return ''.join(result)