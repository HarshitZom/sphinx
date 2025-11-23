"""
    test_ext_autodoc_private_members
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Test the autodoc extension.  This tests mainly for private-members option.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import pytest

from test_ext_autodoc import do_autodoc


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_private_field(app):
    app.config.autoclass_content = 'class'
    options = {"members": None}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert list(actual) == [
        '',
        '.. py:module:: target.private',
        '',
        '',
        '.. py:function:: _public_function(name)',
        '   :module: target.private',
        '',
        '   public_function is a docstring().',
        '',
        '   :meta public:',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_private_field_and_private_members(app):
    app.config.autoclass_content = 'class'
    options = {"members": None,
               "private-members": None}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert list(actual) == [
        '',
        '.. py:module:: target.private',
        '',
        '',
        '.. py:class:: PrivateClass()',
        '   :module: target.private',
        '',
        '   A class with private members.',
        '',
        '',
        '.. py:function:: _private_function_1(name)',
        '   :module: target.private',
        '',
        '   private_function_1 is a docstring().',
        '',
        '',
        '.. py:function:: _private_function_2(name)',
        '   :module: target.private',
        '',
        '   private_function_2 is a docstring().',
        '',
        '',
        '.. py:function:: _public_function(name)',
        '   :module: target.private',
        '',
        '   public_function is a docstring().',
        '',
        '   :meta public:',
        '',
        '',
        '.. py:function:: private_function(name)',
        '   :module: target.private',
        '',
        '   private_function is a docstring().',
        '',
        '   :meta private:',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_private_field_and_private_members_specific(app):
    """Test that :private-members: accepts specific member names."""
    app.config.autoclass_content = 'class'
    options = {"members": None,
               "private-members": "_private_function_1,_private_function_2"}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert list(actual) == [
        '',
        '.. py:module:: target.private',
        '',
        '',
        '.. py:function:: _private_function_1(name)',
        '   :module: target.private',
        '',
        '   private_function_1 is a docstring().',
        '',
        '',
        '.. py:function:: _private_function_2(name)',
        '   :module: target.private',
        '',
        '   private_function_2 is a docstring().',
        '',
        '',
        '.. py:function:: _public_function(name)',
        '   :module: target.private',
        '',
        '   public_function is a docstring().',
        '',
        '   :meta public:',
        '',
        '',
        '.. py:function:: private_function(name)',
        '   :module: target.private',
        '',
        '   private_function is a docstring().',
        '',
        '   :meta private:',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_private_field_and_private_members_specific_single(app):
    """Test that :private-members: accepts a single specific member name."""
    app.config.autoclass_content = 'class'
    options = {"members": None,
               "private-members": "_private_function_1"}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert list(actual) == [
        '',
        '.. py:module:: target.private',
        '',
        '',
        '.. py:function:: _private_function_1(name)',
        '   :module: target.private',
        '',
        '   private_function_1 is a docstring().',
        '',
        '',
        '.. py:function:: _public_function(name)',
        '   :module: target.private',
        '',
        '   public_function is a docstring().',
        '',
        '   :meta public:',
        '',
        '',
        '.. py:function:: private_function(name)',
        '   :module: target.private',
        '',
        '   private_function is a docstring().',
        '',
        '   :meta private:',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_class_private_members_specific(app):
    """Test that :private-members: works with class members."""
    app.config.autoclass_content = 'class'
    options = {"members": None,
               "private-members": "_private_method_1,_private_method_2"}
    actual = do_autodoc(app, 'class', 'target.private.PrivateClass', options)
    assert list(actual) == [
        '',
        '.. py:class:: PrivateClass()',
        '   :module: target.private',
        '',
        '   A class with private members.',
        '',
        '',
        '   .. py:method:: PrivateClass._private_method_1()',
        '      :module: target.private',
        '',
        '      A private method 1.',
        '',
        '',
        '   .. py:method:: PrivateClass._private_method_2()',
        '      :module: target.private',
        '',
        '      A private method 2.',
        '',
        '',
        '   .. py:method:: PrivateClass.public_method()',
        '      :module: target.private',
        '',
        '      A public method.',
        '',
    ]
