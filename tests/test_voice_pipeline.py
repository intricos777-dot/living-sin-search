import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import unittest
from core.state.store import encrypt_state, decrypt_state
from core.tts.speaker import TtsSpeaker
from core.stt.listener import SttListener

class TestVoicePipeline(unittest.TestCase):
    def test_encrypted_state_roundtrip(self):
        data = {"foo": "bar", "count": 5}
        blob = encrypt_state(data)
        self.assertIsInstance(blob, str)
        out = decrypt_state(blob)
        self.assertEqual(out, data)

    def test_tts_speaker_init(self):
        speaker = TtsSpeaker()
        self.assertIsNotNone(speaker.voice)

    def test_stt_listener_init(self):
        listener = SttListener()
        self.assertIsNotNone(listener.model)

if __name__ == "__main__":
    unittest.main()
