import logging
from time import time

import numpy as np
import sounddevice as sd

from fox_ears.config.config import Config


class TranscriptionService:
    def __init__(self, cfg: Config):
        self.logger = logging.getLogger("Transcription Service")
        self.info = self.logger.isEnabledFor(logging.INFO)

        if self.info:
            time_init = time()

        self.cfg = cfg

        self.SAMPLE_RATE = 16000
        self.CHUNK_SIZE = 32000

        if self.info:
            self.logger.info(f"initialized ({time() - time_init:.2f}s)")

    def __call__(self):
        self._listen()

    def _listen(self):
        if self.info:
            self.logger.info(f"Listening for speech...")

        print("DEVICES:", sd.query_devices())

        with sd.InputStream(samplerate=self.SAMPLE_RATE, channels=1, dtype="int16") as stream:
            while True:
                audio, _ = stream.read(self.CHUNK_SIZE)
                audio = audio.flatten().astype(np.float32)

                print("AAAAAAA", audio[:8])
