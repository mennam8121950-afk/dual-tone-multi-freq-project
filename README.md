# DTMF Generation and Decoding System

A modular Python project for generating, filtering, analyzing, and decoding Dual-Tone Multi-Frequency (DTMF) signals across both simulation and real-time microphone recording.

## Features

- **Full 4x4 Keypad Support:** Supports digits `0-9`, `*`, `#`, and `A-D` across low frequencies (`697, 770, 852, 941 Hz`) and high frequencies (`1209, 1336, 1477, 1633 Hz`).
- **Two Operating Modes:**
  - **Simulation Mode (`1`):** Generates DTMF sequences with silence intervals and additive white Gaussian noise at a configurable SNR.
  - **Microphone Mode (`2`):** Captures real audio via `sounddevice`, removes DC offset, and applies peak normalization (`[-1.0, 1.0]`) before processing.
- **Digital Bandpass Filtering (`650 Hz – 1700 Hz`):** Applies zero-phase FIR (`firwin` + `filtfilt`) and IIR Butterworth (`butter` + `sosfiltfilt`) bandpass filters to isolate DTMF frequencies while preserving `1633 Hz` and avoiding phase distortion.
- **FFT-Based Decoder:** Frames signals (`40 ms` window, `10 ms` hop), computes an `8192`-point Hanning-windowed `rfft`, checks peak prominence, and confirms repeated detections across consecutive frames.
- **Signal & Filter Visualization:** Plots Time Domain waveforms, FFT spectra, Spectrograms, DTFT frequency analysis, and FIR/IIR magnitude frequency responses.

## Project Structure

- `main.py` — Entry point managing mode selection, filtering, decoding comparison, and plots.
- `dtmf_generator.py` — Frequency map (`FS = 8000 Hz`), tone/sequence synthesis, noise injection, and normalized microphone recording.
- `filtering.py` — FIR and IIR bandpass filters (`650–1700 Hz`).
- `dtmf_decoder.py` — Frame-level FFT peak detection and sequence decoding.
- `signal_analysis.py` — Time Domain, FFT, Spectrogram, and DTFT plots.
- `visualization.py` — FIR and IIR frequency response plots (`freqz` and `sosfreqz`).
- `requirements.txt` — Python package dependencies.

## Installation

Install the required dependencies from the project directory:

```bash
pip install -r requirements.txt