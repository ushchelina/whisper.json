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
        as_mp3 = main.as_mp3

        def mock_decode(model, mp3, language):
            """Mock decode function."""
            print(model, mp3, language)
            return json.load(open(self.fixture('short.json'), 'r', encoding='utf-8'))

        main.decode = mock_decode
        main.get_model = lambda device: "Whisper model " + device
        main.as_mp3 = lambda media_file, mp3_file: 0

        assert main.main(options) == 0
        options.task_toml = self.fixture('empty.toml')
        assert main.main(options) == 0

        main.decode = decode
        main.get_model = get_model
        main.as_mp3 = as_mp3

    def test_is_mp3(self):
        """Check is_mp3 function."""
        from main import is_mp3

        assert is_mp3('xxx.mp3')
        assert not is_mp3('xxx.zzz')

    def test_as_mp3(self):
        """Check as_mp3 function."""
        import main

        subprocess_run = main.subprocess.run
        main.subprocess.run = lambda cmd, check=True, capture_output=True: None

        assert main.as_mp3(self.fixture("short.m4a"), self.build("short_m4a.mp3")) == 1
        assert main.as_mp3(self.fixture("short.mp3"), self.build("short_mp3.mp3")) == 0

        main.subprocess.run = subprocess_run
