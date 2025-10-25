"""
Tests for core TOW functionality.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tow import TOW


def test_tow_initialization():
    """Test TOW class initialization."""
    tow = TOW()
    assert tow.name == "TOW"

    tow_custom = TOW(name="CustomTOW")
    assert tow_custom.name == "CustomTOW"


def test_tow_run():
    """Test TOW run method."""
    tow = TOW()
    result = tow.run()
    assert result is True


def test_tow_repr():
    """Test TOW string representation."""
    tow = TOW(name="TestTOW")
    assert repr(tow) == "TOW(name='TestTOW')"
