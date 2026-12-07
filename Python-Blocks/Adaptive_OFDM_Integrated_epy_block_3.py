import numpy as np
import pmt
from gnuradio import gr


class blk(gr.sync_block):

    def __init__(self):

        gr.sync_block.__init__(
            self,
            name="Active Modulation Monitor",
            in_sig=[np.complex64],
            out_sig=[np.float32]
        )

        self.mode = 4

    def work(self, input_items, output_items):

        data = input_items[0]
        out = output_items[0]
        start = self.nitems_read(0)

        tags = self.get_tags_in_range(
            0,
            start,
            start + len(data),
            pmt.intern("mod_order")
        )

        pos = 0

        for tag in tags:

            offset = int(tag.offset - start)
            out[pos:offset] = self.mode

            self.mode = pmt.to_long(tag.value)
            pos = offset

        out[pos:len(data)] = self.mode

        return len(data)