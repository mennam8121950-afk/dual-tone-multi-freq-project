import numpy as np
import matplotlib.pyplot as plt

from scipy.signal import freqz, sosfreqz

from dtmf_generator import FS


# FILTER FREQUENCY RESPONSE

def plot_filter_response(fir, iir):

    fig, axes = plt.subplots(
        2, 1,
        figsize=(12, 9)
    )

    fir_freq, fir_h = freqz(
        fir,
        worN=2048,
        fs=FS
    )

    iir_freq, iir_h = sosfreqz(
        iir,
        worN=2048,
        fs=FS
    )

    axes[0].plot(
        fir_freq,
        20 * np.log10(np.abs(fir_h) + 1e-12)
    )

    axes[0].set_title(
        "FIR Bandpass Filter Frequency Response"
    )

    axes[0].set_xlabel("Frequency (Hz)")
    axes[0].set_ylabel("Magnitude (dB)")
    axes[0].grid(True, alpha=0.4)

    axes[1].plot(
        iir_freq,
        20 * np.log10(np.abs(iir_h) + 1e-12)
    )

    axes[1].set_title(
        "IIR Bandpass Filter Frequency Response"
    )

    axes[1].set_xlabel("Frequency (Hz)")
    axes[1].set_ylabel("Magnitude (dB)")
    axes[1].grid(True, alpha=0.4)

    fig.suptitle(
        "FIR AND IIR FILTER ANALYSIS",
        fontsize=17,
        fontweight='bold'
    )

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()