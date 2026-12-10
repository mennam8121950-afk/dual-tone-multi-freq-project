# ==========================================
# DTMF GENERATION AND DECODING - MAIN
# ==========================================

from dtmf_generator import (
    dtmf,
    generate_sequence,
    add_noise,
    record_audio
)

from filtering import (
    apply_fir,
    apply_iir
)

from dtmf_decoder import decode_audio

from signal_analysis import (
    plot_analysis,
    plot_dtft
)

from visualization import plot_filter_response


# ==========================================
# 1. START PROGRAM
# ==========================================

print("\n===================================")
print("   DTMF GENERATION AND DECODING")
print("===================================")

print("\n1 - Simulation Mode")
print("2 - Microphone Mode")

mode = input("\nChoose mode: ")


# ==========================================
# 2. SELECT INPUT MODE
# ==========================================

if mode == '1':

    numbers = input(
        "\nEnter DTMF digits (0-9, *, #, A-D): "
    ).replace(" ", "").upper()

    if not numbers or any(d not in dtmf for d in numbers):
        raise ValueError("Invalid DTMF digits!")

    original_signal = generate_sequence(numbers)

    noisy_signal = add_noise(
        original_signal,
        snr=20
    )

    print("\nSimulation signal generated successfully.")


elif mode == '2':

    numbers = None

    print("\nMicrophone Mode Selected.")

    noisy_signal = record_audio()

    original_signal = noisy_signal.copy()


else:

    raise ValueError("Invalid mode!")


# ==========================================
# 3. APPLY DIGITAL FILTERS
# ==========================================

fir_signal, fir_coeff = apply_fir(noisy_signal)

iir_signal, iir_coeff = apply_iir(noisy_signal)


# ==========================================
# 4. DECODE AND COMPARE
# ==========================================

results = {
    "Before Filtering": decode_audio(noisy_signal),
    "After FIR Filtering": decode_audio(fir_signal),
    "After IIR Filtering": decode_audio(iir_signal)
}

print("\n===================================")
print("          DECODING RESULTS")
print("===================================")

for name, result in results.items():

    print(
        name + ":",
        result if result else "No digits detected"
    )


if mode == '1':

    print("\nExpected Digits:", numbers)

    print(
        "FIR Result Correct:",
        results["After FIR Filtering"] == numbers
    )

    print(
        "IIR Result Correct:",
        results["After IIR Filtering"] == numbers
    )


# ==========================================
# 5. DISPLAY SIGNAL ANALYSIS
# ==========================================

signals = [
    noisy_signal,
    fir_signal,
    iir_signal
]

names = [
    "Before Filtering",
    "After FIR Filtering",
    "After IIR Filtering"
]

print("\nDisplaying Time Domain, FFT and Spectrogram...")

plot_analysis(signals, names)


# ==========================================
# 6. DISPLAY DTFT
# ==========================================

print("\nDisplaying DTFT Analysis...")

plot_dtft(signals, names)


# ==========================================
# 7. FILTER FREQUENCY RESPONSE
# ==========================================

print("\nDisplaying Filter Frequency Responses...")

plot_filter_response(fir_coeff, iir_coeff)


# ==========================================
# 8. FINISH
# ==========================================

print("\n===================================")
print("       PROJECT FINISHED")
print("===================================")

print("\nProject Includes:")

print("1. DTMF Signal Generation")
print("2. Noise Addition")
print("3. FIR Bandpass Filtering")
print("4. IIR Bandpass Filtering")
print("5. Time Domain Analysis")
print("6. FFT Frequency Analysis")
print("7. DTFT Frequency Analysis")
print("8. Spectrogram Analysis")
print("9. Filter Frequency Response")
print("10. DTMF Digit Detection")

print("\n===================================")