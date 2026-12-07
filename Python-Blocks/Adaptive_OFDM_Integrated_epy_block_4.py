import numpy as np
from gnuradio import gr


class blk(gr.sync_block):

    def __init__(self, fft_len=64, alpha=0.01):

        gr.sync_block.__init__(
            self,
            name="Pilot SNR Estimator",
            in_sig=[(np.complex64, fft_len)],
            out_sig=[np.float32]
        )

        self.fft_len = fft_len
        self.alpha = alpha

        self.pilot_indices = np.array(
            [-21, -7, 7, 21]
        ) + fft_len // 2

        self.pilot_ref = np.array(
            [1, 1, 1, -1],
            dtype=np.complex64
        )

        self.signal_power = 0.0
        self.noise_power = 0.0

    def work(self, input_items, output_items):

        frames = input_items[0]
        out = output_items[0]

        for i, frame in enumerate(frames):

            pilots = (
                frame[self.pilot_indices]
                / self.fft_len
            )

            h = np.mean(
                pilots * np.conj(self.pilot_ref)
            )

            expected = h * self.pilot_ref

            signal = np.abs(h)**2

            noise = np.sum(
                np.abs(pilots - expected)**2
            ) / 3.0

            self.signal_power = (
                (1 - self.alpha) * self.signal_power
                + self.alpha * signal
            )

            self.noise_power = (
                (1 - self.alpha) * self.noise_power
                + self.alpha * noise
            )

            snr = 10 * np.log10(
                max(self.signal_power, 1e-12)
                / max(self.noise_power, 1e-12)
            )

            out[i] = np.clip(snr, -30, 80)

        return len(frames)