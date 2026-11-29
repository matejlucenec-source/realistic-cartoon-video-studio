import os
import tempfile
import unittest
from unittest.mock import patch

import config


class RuntimeCredentialTests(unittest.TestCase):
    def test_google_key_is_used_as_gemini_tts_key(self):
        with tempfile.TemporaryDirectory() as directory:
            config_path = os.path.join(directory, "config.json")
            with patch.object(config, "CONFIG_FILE", config_path), \
                 patch.dict(os.environ, {"GOOGLE_API_KEY": "google-test-key"}, clear=False), \\
                 patch.object(config, "save_config"):
                os.environ.pop("GEMINI_API_KEY", None)
                loaded = config.load_config()
            self.assertEqual(loaded["GEMINI_API_KEY"], "google-test-key")

    def test_wavespeed_key_is_loaded_and_aliases_are_synchronized(self):
        with tempfile.TemporaryDirectory() as directory:
            config_path = os.path.join(directory, "config.json")
            with patch.object(config, "CONFIG_FILE", config_path), \
                 patch.dict(os.environ, {"WAVESPEED_API_KEY": "wavespeed-test-key"}, clear=False), \\
                 patch.object(config, "save_config"):
                os.environ.pop("WAVESPEED_AI_KEY", None)
                loaded = config.load_config()
            self.assertEqual(loaded["WAVESPEED_API_KEY"], "wavespeed-test-key")
            self.assertEqual(loaded["WAVESPEED_AI_KEY"], "wavespeed-test-key")


if __name__ == "__main__":
    unittest.main()
