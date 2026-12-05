# Design and Implementation of an SNR-Based Adaptive OFDM Transceiver Using GNU Radio

## 1. Abstract

Orthogonal Frequency Division Multiplexing (OFDM) is a multicarrier modulation technique widely used in modern wireless communication systems. However, varying channel conditions, noise and interference can affect transmission reliability and data rate.

This project presents an Adaptive OFDM communication system implemented using GNU Radio Companion. The system supports three digital modulation schemes: QPSK, 16-QAM and 64-QAM. Based on the estimated Signal-to-Noise Ratio (SNR), an adaptive modulation controller selects a suitable modulation scheme according to the channel conditions.

Under poor channel conditions, QPSK provides better noise tolerance, whereas higher-order modulation schemes such as 16-QAM and 64-QAM support higher data rates under favourable conditions.

The system incorporates OFDM signal processing, channel noise simulation, pilot-based SNR estimation, adaptive modulation control, BER monitoring and throughput evaluation.

The primary objective is to achieve a balance between transmission reliability and data rate through SNR-based adaptive modulation.

## 2. Project Objectives

- Design and implement an OFDM transmitter and receiver using GNU Radio.
- Integrate QPSK, 16-QAM and 64-QAM modulation schemes.
- Estimate channel conditions using pilot-based SNR estimation.
- Develop an adaptive modulation controller based on estimated SNR.
- Incorporate hysteresis to reduce unnecessary modulation switching.
- Evaluate communication performance using BER and throughput monitoring.
- Analyse system behaviour under different channel noise conditions.

## 3. Technologies Used

- GNU Radio Companion (GRC)
- Python
- Digital Signal Processing (DSP)
- Orthogonal Frequency Division Multiplexing (OFDM)
- Digital Modulation Techniques
- Software-Defined Radio (SDR) Concepts

## 4. System Architecture

The proposed system consists of the following functional blocks:

1. Random Data Generation
2. Adaptive Modulation
3. OFDM Transmitter
4. AWGN Channel Simulation
5. OFDM Receiver
6. Pilot-Based SNR Estimation
7. Adaptive SNR Controller
8. Adaptive Demodulation
9. BER and Throughput Monitoring

The transmitter and receiver are integrated with an adaptive control mechanism to select modulation schemes according to estimated channel conditions.

## 5. Working Principle

The complete system operates through the following stages:

### 5.1 Random Data Generation

A random source generates the input data stream, which is passed to the adaptive modulation section.

### 5.2 Adaptive Modulation

The system supports three modulation schemes:

- QPSK
- 16-QAM
- 64-QAM

The modulation scheme is selected according to the estimated SNR and adaptive controller decisions.

### 5.3 OFDM Signal Generation

The modulated symbols undergo OFDM processing through:

- OFDM Carrier Allocation
- Inverse Fast Fourier Transform (IFFT)
- Cyclic Prefix Insertion

These operations generate the OFDM transmit signal.

### 5.4 Channel Simulation

An Additive White Gaussian Noise (AWGN) channel is incorporated to simulate noisy communication conditions and evaluate system behaviour.

### 5.5 OFDM Signal Reception

At the receiver, the received signal undergoes:

- Cyclic Prefix Removal
- Fast Fourier Transform (FFT)
- OFDM Signal Recovery
- Equalization and subsequent signal processing

### 5.6 SNR Estimation and Adaptive Control

Pilot-based SNR estimation is used to evaluate the received signal quality.

The estimated SNR is supplied to the adaptive SNR controller, which determines the appropriate modulation scheme.

A hysteresis mechanism helps prevent unnecessary rapid switching when the estimated SNR fluctuates around modulation decision thresholds.

### 5.7 Demodulation and Performance Evaluation

The adaptive demodulator recovers the transmitted information according to the selected modulation scheme.

BER and throughput monitoring blocks are incorporated to evaluate communication performance.

## 6. Adaptive Modulation Operation

The system supports three modulation schemes based on the estimated channel SNR.

| Channel Condition | Modulation Scheme | Expected Behaviour |
|---|---|---|
| Low SNR | QPSK | Better noise tolerance |
| Medium SNR | 16-QAM | Balanced data rate and reliability |
| High SNR | 64-QAM | Higher data rate |

The adaptive controller uses configured SNR decision thresholds to select the modulation scheme.

The hysteresis mechanism improves switching stability by reducing unnecessary transitions between modulation schemes when channel conditions fluctuate near the decision thresholds.

*Note: The actual SNR thresholds depend on the values configured in the GNU Radio flowgraph.*

## 7. Performance Evaluation

The system incorporates monitoring mechanisms to evaluate its communication performance.

### 7.1 Signal-to-Noise Ratio (SNR)

Pilot-based SNR estimation provides information about the received signal quality and supports adaptive modulation decisions.

### 7.2 Bit Error Rate (BER)

BER monitoring evaluates the number of incorrectly received bits relative to the total number of transmitted bits.

### 7.3 Throughput

Throughput monitoring evaluates the effective data transmission rate of the communication system.

These parameters help analyse the behaviour of different modulation schemes under varying noise conditions.

## 8. Applications

Potential application areas of adaptive OFDM include:

1. 4G and 5G wireless communication systems.
2. Wi-Fi communication networks.
3. Wireless broadband systems.
4. Railway wireless communication.
5. Industrial wireless sensor networks.

*These are potential application areas of the underlying technology, not direct deployments of this project.*

## 9. Advantages

- Supports multiple digital modulation schemes.
- Adapts modulation according to estimated channel SNR.
- Balances data rate and transmission reliability.
- Uses OFDM for multicarrier signal transmission.
- Incorporates pilot-based SNR estimation.
- Includes hysteresis-based adaptive switching.
- Provides BER and throughput monitoring.
- Enables software-based evaluation under different noise conditions.

## 10. Conclusion

This project presents the implementation of an SNR-based Adaptive OFDM communication system using GNU Radio Companion.

The system integrates QPSK, 16-QAM and 64-QAM modulation schemes with OFDM signal processing, pilot-based SNR estimation and adaptive modulation control.

By selecting a suitable modulation scheme according to estimated channel conditions, the system aims to balance transmission reliability and data rate. BER and throughput monitoring mechanisms are also incorporated to evaluate communication performance.

The developed system demonstrates the application of adaptive modulation in OFDM communication and provides a software-based platform for analysing its behaviour under varying channel conditions.

## 11. Repository Contents

The repository contains the GNU Radio Companion flowgraph, its corresponding Python implementation, supporting project documentation and selected simulation results.

## 12. Project Status

**Status: Completed – Software Implementation**

The adaptive OFDM system has been developed using GNU Radio Companion, incorporating multiple modulation schemes, SNR-based adaptive control and performance monitoring.
