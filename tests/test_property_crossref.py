"""
    test_property_crossref
    ~~~~~~~~~~~~~~~~~~~~~~

    Test property type annotation cross-references.

    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import pytest

from tests.test_ext_autodoc import do_autodoc


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_property_with_type_annotation_crossref(app):
    """Test that property type annotations are properly cross-referenced."""
    actual = do_autodoc(app, 'property', 'target.property_crossref.Square.end')
    assert list(actual) == [
        '',
        '.. py:property:: Square.end',
        '   :module: target.property_crossref',
        '   :type: target.property_crossref.Point',
        '',
        "   Square's end position (bottom-right corner).",
        '',
    ]
