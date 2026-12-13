import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import blogbot


def test_entrypoint_imports():
    assert callable(blogbot.publish_messages)
