import numpy as np
import pmt
from gnuradio import gr, digital


class blk(gr.basic_block):

    def __init__(self, mod_order=4, auto_mode=0):

        gr.basic_block.__init__(
            self,
            name="Adaptive Modulator",
            in_sig=[np.uint8],
            out_sig=[np.complex64]
        )

        self.mod_order = int(mod_order)
        self.manual_mode = int(mod_order)
        self.auto_mode = int(auto_mode)

        self.tables = {
            4: digital.constellation_qpsk().points(),

            16: digital.constellation_16qam().points(),

            64: digital.qam_constellation(
                64,
                differential=False,
                mod_code="gray"
            ).points()
        }

        self.set_output_multiple(48)
        self.set_tag_propagation_policy(gr.TPP_DONT)

        # Automatic modulation message input
        self.message_port_register_in(
            pmt.intern("modulation")
        )

        self.set_msg_handler(
            pmt.intern("modulation"),
            self.handle_modulation
        )

    # Manual modulation selection
    def set_mod_order(self, mod_order):

        mode = int(mod_order)

        if mode in (4, 16, 64):
            self.manual_mode = mode

            if self.auto_mode == 0:
                self.mod_order = mode

    # Manual / Automatic operating mode
    def set_auto_mode(self, auto_mode):

        self.auto_mode = int(auto_mode)

        if self.auto_mode == 0:
            self.mod_order = self.manual_mode

    # Receive automatic controller decision
    def handle_modulation(self, msg):

        mode = pmt.to_long(msg)

        if self.auto_mode == 1:
            if mode in (4, 16, 64):
                self.mod_order = mode

    def forecast(self, noutput_items, ninputs):
        return [36]

    def general_work(self, input_items, output_items):

        data = input_items[0]
        out = output_items[0]

        mode = int(self.mod_order)

        k = {4: 2, 16: 4, 64: 6}[mode]

        frame_bytes = 48 * k // 8

        if len(data) < frame_bytes or len(out) < 48:
            return 0

        bits = np.unpackbits(
            data[:frame_bytes],
            bitorder="little"
        ).reshape(48, k)

        indices = bits @ (2 ** np.arange(k))

        table = np.asarray(
            self.tables[mode],
            dtype=np.complex64
        )

        # Equal average signal power
        table = table / np.sqrt(
            np.mean(np.abs(table)**2)
        )

        out[:48] = table[indices]

        # Frame-level modulation synchronization
        self.add_item_tag(
            0,
            self.nitems_written(0),
            pmt.intern("mod_order"),
            pmt.from_long(mode)
        )

        self.consume(0, frame_bytes)

        return 48