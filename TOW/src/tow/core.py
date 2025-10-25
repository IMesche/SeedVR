"""
Core functionality for TOW project.
"""


class TOW:
    """
    Main TOW class.
    """

    def __init__(self, name: str = "TOW"):
        """
        Initialize TOW instance.

        Args:
            name: Name of the TOW instance
        """
        self.name = name

    def run(self):
        """
        Run the main TOW functionality.
        """
        print(f"TOW {self.name} is running!")
        return True

    def __repr__(self):
        return f"TOW(name='{self.name}')"
