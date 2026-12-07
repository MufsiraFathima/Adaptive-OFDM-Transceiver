import numpy as np
import time
from gnuradio import gr


class blk(gr.sync_block):

    def __init__(self):

        gr.sync_block.__init__(
            self,
            name="Throughput Monitor",
            in_sig=[np.uint8],
            out_sig=[np.float32]
        )

        self.total_bits = 0
        self.start_time = time.monotonic()
        self.rate = 0.0

    def work(self, input_items, output_items):

        data = input_items[0]
        out = output_items[0]

        self.total_bits += len(data) * 8

        now = time.monotonic()
        elapsed = now - self.start_time

        if elapsed >= 1.0:

            self.rate = self.total_bits / elapsed / 1000

            self.total_bits = 0
            self.start_time = now

        out[:] = self.rate

        return len(data)