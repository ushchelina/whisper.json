"""Module main.py tests.

make test T=test_main.py
"""
import json
from . import TestBase


class TestMain(TestBase):
    """Module main.py."""

    def test_main(self):
        """Check main function."""
        import main

        options = main.PARSER.parse_args([
            self.fixture('task.toml'),
        ])
        decode = main.decode
        get_model = main.get_model

        def mock_decode(model, mp3, language):
            """Mock decode function."""
            print(model, mp3, language)
            return json.load(open(self.fixture('short.json'), 'r', encoding='utf-8'))

        main.decode = mock_decode
        main.get_model = lambda device: "Whisper model " + device

        assert main.main(options) == 0
        options.task_toml = self.fixture('empty.toml')
        assert main.main(options) == 0

        main.decode = decode
        main.get_model = get_model
