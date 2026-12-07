import numpy as np
import pmt
from gnuradio import gr


class blk(gr.sync_block):

    def __init__(self, auto_mode=0, hysteresis=2.0):

        gr.sync_block.__init__(
            self,
            name="Adaptive SNR Controller",
            in_sig=[np.float32],
            out_sig=[]
        )

        self.auto_mode = int(auto_mode)
        self.hysteresis = float(hysteresis)
        self.current_mode = 4
        self.samples = []
        self.counter = 0
        self.force_update = True

        self.message_port_register_out(
            pmt.intern("modulation")
        )

    def set_auto_mode(self, auto_mode):
        self.auto_mode = int(auto_mode)
        self.force_update = True

    def set_hysteresis(self, hysteresis):
        self.hysteresis = float(hysteresis)

    def work(self, input_items, output_items):

        snr = input_items[0]

        for sample in snr:

            self.samples.append(float(sample))
            self.counter += 1

            if self.counter < 200:
                continue

            values = np.asarray(self.samples)
            self.samples = []
            self.counter = 0

            valid = values[np.isfinite(values)]

            if len(valid) == 0:
                if np.all(np.isposinf(values)):
                    value = 80.0
                else:
                    continue
            else:
                value = float(np.mean(valid))

            if self.auto_mode != 1:
                continue

            h = self.hysteresis
            mode = self.current_mode

            if self.force_update:

                if value < 10:
                    mode = 4
                elif value < 20:
                    mode = 16
                else:
                    mode = 64

            elif mode == 4:
                if value >= 20 + h:
                    mode = 64
                elif value >= 10 + h:
                    mode = 16

            elif mode == 16:
                if value < 10 - h:
                    mode = 4
                elif value >= 20 + h:
                    mode = 64

            elif mode == 64:
                if value < 10 - h:
                    mode = 4
                elif value < 20 - h:
                    mode = 16

            if mode != self.current_mode or self.force_update:

                self.current_mode = mode
                self.force_update = False

                self.message_port_pub(
                    pmt.intern("modulation"),
                    pmt.from_long(mode)
                )

                print(
                    f"SNR: {value:.2f} dB | "
                    f"Active modulation: {mode}"
                )

        return len(snr)