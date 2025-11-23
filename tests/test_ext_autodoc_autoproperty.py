"""
    test_ext_autodoc_autoproperty
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Test the autodoc extension.  This tests mainly the Documenters; the auto
    directives are tested in a test source file translated by test_build.

    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import sys

import pytest

from .test_ext_autodoc import do_autodoc


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_properties(app):
    actual = do_autodoc(app, 'property', 'target.properties.Foo.prop')
    assert list(actual) == [
        '',
        '.. py:property:: Foo.prop',
        '   :module: target.properties',
        '   :type: int',
        '',
        '   docstring',
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 9),
                    reason='classmethod properties require Python 3.9+')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_classmethod_properties(app):
    actual = do_autodoc(app, 'property', 'target.classmethod_property.Foo.classmethod_property')
    assert list(actual) == [
        '',
        '.. py:property:: Foo.classmethod_property',
        '   :module: target.classmethod_property',
        '   :classmethod:',
        '',
        '   A classmethod property (Python 3.9+).',
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 10),
                    reason='staticmethod properties require Python 3.10+')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_staticmethod_properties(app):
    actual = do_autodoc(app, 'property', 'target.classmethod_property.Foo.staticmethod_property')
    assert list(actual) == [
        '',
        '.. py:property:: Foo.staticmethod_property',
        '   :module: target.classmethod_property',
        '   :staticmethod:',
        '',
        '   A staticmethod property (Python 3.10+).',
        '',
    ]
