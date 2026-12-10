import numpy as np
import matplotlib.pyplot as plt

from scipy.signal import spectrogram

from dtmf_generator import FS


# TIME DOMAIN, FFT AND SPECTROGRAM

def plot_analysis(signals, names):

    fig, axes = plt.subplots(
        3, 3,
        figsize=(17, 14)
    )

    for i, (signal, name) in enumerate(zip(signals, names)):

        t = np.arange(len(signal)) / FS

        # TIME DOMAIN

        axes[i, 0].plot(t, signal)

        axes[i, 0].set_title(
            name + " - Time Domain",
            pad=10
        )

        axes[i, 0].set_xlabel("Time (Seconds)")
        axes[i, 0].set_ylabel("Amplitude")
        axes[i, 0].grid(True, alpha=0.4)

        # FFT ANALYSIS

        fft_values = np.abs(
            np.fft.rfft(
                signal * np.hanning(len(signal))
            )
        )

        freq = np.fft.rfftfreq(
            len(signal), 1 / FS
        )

        axes[i, 1].plot(freq, fft_values)

        axes[i, 1].set_title(
            name + " - FFT Analysis",
            pad=10
        )

        axes[i, 1].set_xlabel("Frequency (Hz)")
        axes[i, 1].set_ylabel("Magnitude")
        axes[i, 1].set_xlim(500, 1700)
        axes[i, 1].grid(True, alpha=0.4)

        # SPECTROGRAM

        f, time, Sxx = spectrogram(
            signal,
            fs=FS
        )

        axes[i, 2].pcolormesh(
            time,
            f,
            10 * np.log10(Sxx + 1e-12),
            shading='auto'
        )

        axes[i, 2].set_title(
            name + " - Spectrogram",
            pad=10
        )

        axes[i, 2].set_xlabel("Time (Seconds)")
        axes[i, 2].set_ylabel("Frequency (Hz)")
        axes[i, 2].set_ylim(0, 2000)

    fig.suptitle(
        "DTMF SIGNAL ANALYSIS",
        fontsize=18,
        fontweight='bold'
    )

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()


# DTFT ANALYSIS

def plot_dtft(signals, names):

    fig, axes = plt.subplots(
        3, 1,
        figsize=(14, 11)
    )

    for i, (signal, name) in enumerate(zip(signals, names)):

        x = signal[:min(len(signal), 400)]

        freq = np.linspace(500, 1700, 1500)

        n = np.arange(len(x))

        dtft = np.array([
            np.sum(
                x * np.exp(-1j * 2 * np.pi * f * n / FS)
            )
            for f in freq
        ])

        magnitude = np.abs(dtft)

        axes[i].plot(freq, magnitude)

        axes[i].set_title(
            name + " - DTFT Frequency Analysis",
            fontsize=13,
            pad=12
        )

        axes[i].set_xlabel("Frequency (Hz)")
        axes[i].set_ylabel("Magnitude")

        axes[i].grid(True, alpha=0.4)

    fig.suptitle(
        "DTMF SIGNAL ANALYSIS USING DTFT",
        fontsize=17,
        fontweight='bold'
    )

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()