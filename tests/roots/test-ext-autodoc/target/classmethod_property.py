"""Test module for classmethod property combinations"""


class Foo:
    """A test class with various property types."""

    @property
    def regular_property(self):
        """A regular instance property."""
        return "regular"

    @classmethod
    @property
    def classmethod_property(cls):
        """A classmethod property (Python 3.9+)."""
        return "classmethod_property"

    @staticmethod
    @property
    def staticmethod_property():
        """A staticmethod property (Python 3.10+)."""
        return "staticmethod_property"
