from scipy.signal import butter, sosfiltfilt, firwin, filtfilt

from dtmf_generator import FS


# FIR FILTER

def apply_fir(signal):

    coeff = firwin(
        101,
        [650, 1700],
        pass_zero=False,
        fs=FS
    )

    filtered = filtfilt(coeff, [1.0], signal)

    return filtered, coeff


# IIR FILTER

def apply_iir(signal):

    sos = butter(
        4,
        [650, 1700],
        btype='bandpass',
        fs=FS,
        output='sos'
    )

    filtered = sosfiltfilt(sos, signal)

    return filtered, sos