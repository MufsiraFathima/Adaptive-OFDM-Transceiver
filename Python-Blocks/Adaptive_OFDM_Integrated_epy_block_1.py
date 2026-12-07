import numpy as np
import pmt
from gnuradio import gr, digital


class blk(gr.basic_block):

    def __init__(self, mod_order=4):

        gr.basic_block.__init__(
            self,
            name="Adaptive Demodulator",
            in_sig=[np.complex64],
            out_sig=[np.uint8]
        )

        self.mod_order = int(mod_order)

        self.tables = {
            4: digital.constellation_qpsk().points(),
            16: digital.constellation_16qam().points(),
            64: digital.qam_constellation(
                64,
                differential=False,
                mod_code="gray"
            ).points()
        }

        self.set_output_multiple(36)
        self.set_tag_propagation_policy(gr.TPP_DONT)

    def set_mod_order(self, mod_order):
        self.mod_order = int(mod_order)

    def forecast(self, noutput_items, ninputs):
        return [48]

    def general_work(self, input_items, output_items):

        data = input_items[0]
        out = output_items[0]

        if len(data) < 48:
            return 0

        start = self.nitems_read(0)

        tags = self.get_tags_in_range(
            0,
            start,
            start + 48,
            pmt.intern("mod_order")
        )

        frame_tags = [
            tag for tag in tags
            if tag.offset == start
        ]

        if not frame_tags:
            raise RuntimeError(
                "Missing modulation tag at frame boundary"
            )

        mode = pmt.to_long(frame_tags[0].value)

        if mode not in self.tables:
            raise RuntimeError("Invalid modulation order")

        k = {4: 2, 16: 4, 64: 6}[mode]
        frame_bytes = 48 * k // 8

        if len(out) < frame_bytes:
            return 0

        table = np.asarray(
            self.tables[mode],
            dtype=np.complex64
        )

        table = table / np.sqrt(
            np.mean(np.abs(table)**2)
        )

        distances = np.abs(
            data[:48, None] - table[None, :]
        )**2

        indices = np.argmin(distances, axis=1)

        bits = (
            (indices[:, None] >> np.arange(k)) & 1
        ).astype(np.uint8)

        recovered = np.packbits(
            bits.reshape(-1),
            bitorder="little"
        )

        out[:frame_bytes] = recovered

        self.consume(0, 48)

        return frame_bytes