"""
Basic example of using TOW.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tow import TOW
from tow.utils import hello_tow


def main():
    """Run basic TOW example."""
    print(hello_tow())

    # Create TOW instance
    tow = TOW(name="Example")
    print(f"Created: {tow}")

    # Run TOW
    tow.run()


if __name__ == "__main__":
    main()
