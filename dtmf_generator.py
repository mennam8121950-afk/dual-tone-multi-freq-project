import numpy as np

# DTMF SETTINGS

FS = 8000

dtmf = {
    '1': (697, 1209), '2': (697, 1336), '3': (697, 1477), 'A': (697, 1633),
    '4': (770, 1209), '5': (770, 1336), '6': (770, 1477), 'B': (770, 1633),
    '7': (852, 1209), '8': (852, 1336), '9': (852, 1477), 'C': (852, 1633),
    '*': (941, 1209), '0': (941, 1336), '#': (941, 1477), 'D': (941, 1633)
}

LOW = [697, 770, 852, 941]
HIGH = [1209, 1336, 1477, 1633]


# SIGNAL GENERATION

def generate_dtmf(digit, duration=0.35):

    low, high = dtmf[digit]

    t = np.arange(int(FS * duration)) / FS

    signal = 0.5 * (
        np.sin(2 * np.pi * low * t) +
        np.sin(2 * np.pi * high * t)
    )

    return signal


def generate_sequence(numbers):

    silence = np.zeros(int(FS * 0.15))

    return np.concatenate([
        part
        for digit in numbers
        for part in (generate_dtmf(digit), silence)
    ])


# ADD NOISE

def add_noise(signal, snr=20):

    power = np.mean(signal ** 2)

    noise_power = power / (10 ** (snr / 10))

    noise = np.random.normal(
        0, np.sqrt(noise_power), len(signal)
    )

    return signal + noise


# MICROPHONE RECORDING WITH NORMALIZATION

def record_audio():

    try:
        import sounddevice as sd  # type: ignore[import-not-found]
    except ImportError:
        raise RuntimeError(
            "Microphone recording requires the 'sounddevice' package. "
            "Install it with 'pip install sounddevice'."
        )

    duration = float(input("Recording duration (seconds): "))

    print("\nRecording started...")
    print("Play DTMF tones near the microphone.")

    audio = sd.rec(
        int(duration * FS),
        samplerate=FS,
        channels=1,
        dtype='float32'
    )

    sd.wait()

    print("Recording finished.")

    signal = audio.flatten().astype(np.float64)

    # Remove DC offset and normalize peak amplitude to [-1.0, 1.0]
    signal = signal - np.mean(signal)
    peak = np.max(np.abs(signal))
    if peak > 1e-6:
        signal = signal / peak

    return signal