#!/usr/bin/env python3
"""
Demo script to test overloaded method signature extraction.

This simulates SWIG-wrapped C++ classes with overloaded methods.
"""

class SwigWrappedClass:
    """A class with overloaded methods (like SWIG generates)."""

    def process(self):
        """process(x: int) -> str
        process(x: float, y: int) -> str
        process(x: str, y: str, z: int = 0) -> int

        Process input in various ways depending on argument types.

        This method is overloaded to handle different argument combinations.
        """
        pass

    def calculate(self):
        """calculate(a: int, b: int) -> int
        calculate(a: float, b: float) -> float

        Calculate the result based on input types.
        """
        pass

if __name__ == "__main__":
    print("Testing overloaded signature extraction with autodoc_docstring_signature")
    print("When autodoc_docstring_signature is enabled, Sphinx will now extract")
    print("ALL overloaded signatures from the docstring, not just the first one.")
