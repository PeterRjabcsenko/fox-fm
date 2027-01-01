import logging
from time import sleep, time

import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

from fox_ears.config.config import Config


class TranscriptionService:
    def __init__(self, cfg: Config):
        self.logger = logging.getLogger("Transcription Service")
        self.info = self.logger.isEnabledFor(logging.INFO)

        if self.info:
            time_init = time()

        self.cfg = cfg

        self.SAMPLE_RATE = 16000
        self.CHUNK_SIZE = 160000
        self.model = WhisperModel("large-v3")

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
                #for n in (2, 1):
                #    print(f"{n}...")
                #    sleep(1)
                print("RECORDING!\n")

                available = stream.read_available
                if available:
                    stream.read(available)

                audio, _ = stream.read(self.CHUNK_SIZE)
                audio = audio.flatten().astype(np.float32) / 32768.0

                self._translate(audio)
                print("DONE!\n")

    def _translate(self, audio: np.ndarray):
        segments, _ = self.model.transcribe(audio, task="translate")
        text = "".join(segment.text for segment in segments).strip()
        if text:
            print("\n")
            print(text)
            print("\n")
